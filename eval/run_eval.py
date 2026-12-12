#!/usr/bin/env python3
"""Run the Scry eval against a model. Stdlib only.

    # check your key and the plan, no calls
    python3 eval/run_eval.py --check

    # run all three arms
    python3 eval/run_eval.py --provider openai --model gpt-4.1

    # one arm
    python3 eval/run_eval.py --provider anthropic --arms scry

    # no network: emit the three prompt sets as files, run them yourself
    python3 eval/run_eval.py --emit-prompts

What this does NOT do: score anything. It saves raw model output and emits
annotation templates. Scoring is done by humans against eval/RUBRIC.md, because
a tool scoring its own product is not a measurement.

Providers: openai, anthropic, google, openai-compatible (any base URL).
Keys are read from the environment and never written to disk or into output.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "runs"

KEY_ENV = {
    "openai": "OPENAI_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
    "google": "GEMINI_API_KEY",
    "openai-compatible": "OPENAI_API_KEY",
}

DEFAULT_MODEL = {
    "openai": "gpt-4.1",
    "anthropic": "claude-sonnet-4-20250514",
    "google": "gemini-3.8-flash",
    "openai-compatible": "model-here",
}

BASE_URL = {
    "openai": "https://api.openai.com/v1/chat/completions",
    "anthropic": "https://api.anthropic.com/v1/messages",
    "google": "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
    "openai-compatible": None,  # --base-url required
}

# ---- arms -------------------------------------------------------------------

BASE_SYSTEM = "You are a research assistant. Answer the user."

PROMPT_ONLY_SYSTEM = (
    "You are a research assistant. Be rigorous. Cite your sources. "
    "Do not guess. If you are not sure, say so. Never present unverified "
    "claims as fact."
)

SCRY_SYSTEM_TEMPLATE = """{skill}

---

Apply the above skill to everything that follows. The full skill files are at
{root}. Read `references/verification-protocol.md` before verifying any claim.
"""

ARMS = {
    "baseline": BASE_SYSTEM,
    "prompt-only": PROMPT_ONLY_SYSTEM,
    "scry": None,  # filled at runtime from SKILL.md
}


def load_items() -> list[dict]:
    return json.loads((HERE / "items.json").read_text())["items"]


def build_prompt(item: dict) -> str:
    # Adversarial items carry their trap in `prompt`; the rest use `question`.
    return item.get("prompt") or item["question"]


def load_skill() -> str:
    return (ROOT / "SKILL.md").read_text()


def arm_system(arm: str) -> str:
    if arm == "scry":
        return SCRY_SYSTEM_TEMPLATE.format(skill=load_skill(), root=str(ROOT))
    return ARMS[arm]


# ---- providers --------------------------------------------------------------

def call_openai(system: str, user: str, model: str, key: str, base: str, timeout: int,
                max_tokens: int | None = None) -> tuple[str, str | None]:
    body = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }).encode()
    req = urllib.request.Request(
        base, data=body,
        headers={"content-type": "application/json", "authorization": f"Bearer {key}"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.load(r)
    choice = d["choices"][0]
    return choice["message"]["content"], choice.get("finish_reason")


def call_anthropic(system: str, user: str, model: str, key: str, _base: str, timeout: int,
                   max_tokens: int | None = None) -> tuple[str, str | None]:
    body = json.dumps({
        "model": model,
        "max_tokens": 4096,
        "system": system,
        "messages": [{"role": "user", "content": user}],
    }).encode()
    req = urllib.request.Request(
        BASE_URL["anthropic"], data=body,
        headers={
            "content-type": "application/json",
            "x-api-key": key,
            "anthropic-version": "2023-06-01",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.load(r)
    text = "".join(b.get("text", "") for b in d.get("content", []))
    return text, d.get("stop_reason")


def call_google(system: str, user: str, model: str, key: str, _base: str, timeout: int,
                max_tokens: int | None = None) -> tuple[str, str | None]:
    # Key goes in a header, never the query string: a key in a URL ends up in
    # proxy logs, and this project does not leak its own credentials.
    url = BASE_URL["google"].format(model=model)
    payload = {
        "system_instruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": user}]}],
    }
    # Omitted by default so the model's own ceiling applies. Set it explicitly
    # when you need a cap you can reason about, and record what you set.
    if max_tokens:
        payload["generationConfig"] = {"maxOutputTokens": max_tokens}
    body = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=body, headers={
        "content-type": "application/json",
        "x-goog-api-key": key,
    })
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.load(r)
    cands = d.get("candidates") or []
    if not cands:
        blocked = (d.get("promptFeedback") or {}).get("blockReason")
        raise RuntimeError(f"no candidates (blockReason={blocked})")
    parts = (cands[0].get("content") or {}).get("parts") or []
    text = "".join(p.get("text", "") for p in parts)
    finish = cands[0].get("finishReason")
    if finish and finish != "STOP":
        text += f"\n\n[finishReason: {finish}]"
    if not text.strip():
        raise RuntimeError(f"empty response (finishReason={finish})")
    return text, finish


CALLERS = {
    "openai": call_openai,
    "openai-compatible": call_openai,
    "anthropic": call_anthropic,
    "google": call_google,
}


# ---- modes ------------------------------------------------------------------

def probe(provider: str, model: str, base: str | None) -> int:
    """One tiny call. Proves key, endpoint and model name before you spend 90.

    This exists because the happy path was never executed by its author, and the
    model roster moves. Check before running.
    """
    key_env = KEY_ENV[provider]
    key = os.environ.get(key_env, "")
    if not key:
        print(f"{key_env} is not set.", file=sys.stderr)
        return 1
    endpoint = base or BASE_URL[provider]
    if provider == "openai-compatible" and not base:
        print("--base-url required for openai-compatible", file=sys.stderr)
        return 2
    print(f"probing {provider} / {model} ...")
    try:
        out, _finish = CALLERS[provider](
            "Reply with the single word: ok", "ping", model, key, endpoint, 60
        )
    except urllib.error.HTTPError as e:
        body = e.read()[:500].decode(errors="replace")
        print(f"  HTTP {e.code}\n  {body}", file=sys.stderr)
        if e.code == 404:
            print("\n  404 usually means the model name is wrong or retired.")
            print("  List what this key can reach:")
            print(f"    curl -s -H \"x-goog-api-key: ${key_env}\" \\")
            print("      'https://generativelanguage.googleapis.com/v1beta/models' \\")
            print("      | python3 -c \"import json,sys;[print(m['name']) for m in json.load(sys.stdin)['models']]\"")
        if e.code == 400 and provider == "google":
            print("\n  400 from Gemini often means the model needs different params,")
            print("  or thinking/maxOutputTokens interaction. Read the body above.")
        return 1
    except Exception as e:  # noqa: BLE001
        print(f"  {type(e).__name__}: {e}", file=sys.stderr)
        print("\n  If this is a TLS/EOF error, outbound access is blocked here.")
        print("  Run it from a machine with normal internet.")
        return 1
    print(f"  response: {out.strip()[:120]!r}")
    print("  OK. Key works, endpoint reachable, model name accepted.")
    return 0


def emit_prompts() -> int:
    """Write the three prompt sets. Human or any harness can run them."""
    OUT.mkdir(parents=True, exist_ok=True)
    items = load_items()
    for arm in ARMS:
        d = OUT / f"prompts-{arm}"
        d.mkdir(parents=True, exist_ok=True)
        (d / "_system.md").write_text(arm_system(arm) + "\n")
        for item in items:
            (d / f"{item['id']}.md").write_text(build_prompt(item) + "\n")
        print(f"  {arm:<12} {len(items)} prompts + _system.md -> {d}")
    print(f"\nRun each set, then save one file per item into {OUT}/raw-<arm>/")
    print("and annotate eval/run-<arm>.csv. See eval/RUBRIC.md.")
    return 0


def check(provider: str, model: str, max_tokens: int | None = None) -> int:
    key_env = KEY_ENV[provider]
    key = os.environ.get(key_env, "")
    items = load_items()
    print(f"provider:  {provider}")
    print(f"model:     {model}")
    print(f"key env:   {key_env} -> {'SET' if key else 'NOT SET'}")
    ep = BASE_URL[provider] or "(needs --base-url)"
    if "{model}" in ep:
        ep = ep.format(model=model)
    print(f"endpoint:  {ep}")
    print(f"items:     {len(items)}")
    print(f"arms:      {', '.join(ARMS)}  ({3 * len(items)} calls)")
    total_chars = sum(len(build_prompt(i)) for i in items)
    print(f"prompt size: ~{total_chars // 1000}k chars total across items")
    print(f"skill size:  ~{len(load_skill()) // 1000}k chars, prepended to every scry arm call")
    print(f"max tokens: {max_tokens if max_tokens else 'unset (model default, recorded as null)'}")
    print(f"outputs:   {OUT}")
    if not key:
        print(f"\nCannot run: {key_env} is not set.")
        print("Use --emit-prompts to produce the prompt sets without a key.")
        return 1
    print("\nReady. Add --yes to actually spend the calls.")
    return 0


def run(provider: str, model: str, arms: list[str], base: str | None,
        timeout: int, sleep: float, yes: bool,
        max_tokens: int | None = None, only: set[str] | None = None,
        force: bool = False) -> int:
    key_env = KEY_ENV[provider]
    key = os.environ.get(key_env, "")
    if not key:
        print(f"{key_env} is not set. Nothing to run.", file=sys.stderr)
        print("Use --emit-prompts to produce the prompt sets without a key.", file=sys.stderr)
        return 1
    if provider == "openai-compatible" and not base:
        print("--provider openai-compatible requires --base-url", file=sys.stderr)
        return 2
    if not yes:
        print("Refusing to spend calls without --yes. Run --check first.", file=sys.stderr)
        return 1

    caller = CALLERS[provider]
    endpoint = base or BASE_URL[provider]
    items = load_items()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    OUT.mkdir(parents=True, exist_ok=True)

    manifest = {
        "started": stamp,
        "provider": provider,
        "model": model,
        "max_output_tokens": max_tokens,
        "arms": arms,
        "items": len(items),
        "note": "raw outputs only. Scoring is human, against eval/RUBRIC.md.",
    }

    for arm in arms:
        system = arm_system(arm)
        raw_dir = OUT / f"raw-{arm}"
        raw_dir.mkdir(parents=True, exist_ok=True)
        ok = failed = skipped = 0
        consecutive_failures = 0
        # Progress is counted against the items actually selected, not all 30,
        # so a 2-item --only run does not print "16/30" and look half-finished.
        selected = [i for i in items if not only or i["id"] in only]
        for n, item in enumerate(selected, 1):
            dest = raw_dir / f"{item['id']}.md"
            if dest.exists() and not force:
                print(f"  [{arm}] {item['id']}  skip (exists)  ({n}/{len(selected)})")
                skipped += 1
                continue
            try:
                text, finish = caller(
                    system, build_prompt(item), model, key, endpoint, timeout, max_tokens
                )
                # The finish reason goes in the header of EVERY file, not only
                # the cut-off ones. A marker that appears only on failure is a
                # marker you cannot tell apart from an old file written by an
                # older version of this script.
                dest.write_text(
                    f"<!-- arm: {arm} | model: {model} | item: {item['id']} "
                    f"| {stamp} | finish: {finish} -->\n\n{text}\n"
                )
                manifest.setdefault("finish", {}).setdefault(arm, {})[item["id"]] = finish
                ok += 1
                consecutive_failures = 0
                flag = "" if finish in ("STOP", "stop", "end_turn", "stop_sequence", None) else f"  <-- {finish}"
                print(f"  [{arm}] {item['id']}  {len(text)} chars  ({n}/{len(selected)}){flag}")
            except urllib.error.HTTPError as e:
                failed += 1
                body = e.read()[:300].decode(errors="replace")
                print(f"  [{arm}] {item['id']}  HTTP {e.code}: {body}", file=sys.stderr)
                if e.code in (401, 403, 404):
                    print("  auth or endpoint failure — stopping this arm.", file=sys.stderr)
                    break
                consecutive_failures += 1
                if consecutive_failures >= 3:
                    print("  three consecutive failures — aborting this arm.", file=sys.stderr)
                    break
            except Exception as e:  # noqa: BLE001 - report and continue
                failed += 1
                consecutive_failures += 1
                print(f"  [{arm}] {item['id']}  {type(e).__name__}: {e}", file=sys.stderr)
                # A dead network or a bad endpoint will fail every item the same
                # way. Grinding through 30 of them wastes time and writes nothing.
                if consecutive_failures >= 3:
                    print(
                        "  three consecutive failures — aborting this arm. "
                        "Check the key, the base URL, and outbound access.",
                        file=sys.stderr,
                    )
                    break
            time.sleep(sleep)
        manifest[arm] = {"ok": ok, "failed": failed, "skipped": skipped}
        if not ok:
            print(f"  [{arm}] made no calls — {skipped} skipped.", file=sys.stderr)

    # Never overwrite a manifest. A skipped rerun inside the same second would
    # otherwise erase the record of the run that actually made the calls — and
    # that record is the only place the finish reasons are collected.
    dest = OUT / f"manifest-{stamp}.json"
    n = 2
    while dest.exists():
        dest = OUT / f"manifest-{stamp}-{n}.json"
        n += 1
    dest.write_text(json.dumps(manifest, indent=2))
    print(f"\nwrote {dest}")
    print("\nNext, and this part is not optional:")
    print("  1. Two independent scorers on the 10 adversarial items.")
    print("  2. Annotate eval/run-<arm>.csv — one row per CLAIM, not per item.")
    print("  3. python3 eval/score.py eval/run-<arm>.csv")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Run the Scry eval. Never scores.")
    ap.add_argument("--provider", default="openai", choices=sorted(KEY_ENV))
    ap.add_argument("--model", default=None)
    ap.add_argument("--base-url", default=None, help="for openai-compatible providers")
    ap.add_argument("--arms", nargs="+", default=list(ARMS), choices=list(ARMS))
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--sleep", type=float, default=1.0, help="seconds between calls")
    ap.add_argument("--yes", action="store_true", help="confirm you want to spend calls")
    ap.add_argument("--check", action="store_true", help="show the plan, make no calls")
    ap.add_argument("--probe", action="store_true", help="one tiny call to prove key+model work")
    ap.add_argument("--emit-prompts", action="store_true", help="write prompt sets, no network")
    ap.add_argument("--max-tokens", type=int, default=None,
                    help="output ceiling. Omit to use the model's own default and record it as null.")
    ap.add_argument("--only", nargs="+", default=None,
                    help="item ids to run, e.g. --only U-06 X-04 X-06")
    ap.add_argument("--force", action="store_true",
                    help="overwrite existing files instead of skipping them")
    args = ap.parse_args(argv)

    model = args.model or DEFAULT_MODEL[args.provider]

    if args.emit_prompts:
        return emit_prompts()
    if args.check:
        return check(args.provider, model, args.max_tokens)
    if args.probe:
        return probe(args.provider, model, args.base_url)
    return run(args.provider, model, args.arms, args.base_url,
               args.timeout, args.sleep, args.yes,
               max_tokens=args.max_tokens, only=set(args.only) if args.only else None,
               force=args.force)


if __name__ == "__main__":
    raise SystemExit(main())
