#!/usr/bin/env python3
"""Render Scry's README terminal panels (SVG + animated GIF) with Pillow.

Build-time tool. Not part of the skill, not shipped to agents, not imported
by anything at runtime. Dependency: Pillow. No network calls.

    python3 assets/build_visuals.py

Writes:
    assets/terminal-problem.svg
    assets/terminal-solved.svg
    assets/demo-sorting.gif
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent

FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_MONO_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

# Palette — quiet, dark, no neon.
BG = (11, 13, 16)
BG_HEAD = (18, 21, 26)
BORDER = (38, 44, 53)
FG = (200, 208, 218)
DIM = (110, 119, 132)
FAINT = (74, 82, 94)
RED = (220, 110, 110)
AMBER = (218, 178, 108)
GREEN = (128, 190, 138)
BLUE = (128, 162, 210)
VIOLET = (168, 146, 205)

STATUS_COLOUR = {
    "confirmed": GREEN,
    "limited": AMBER,
    "corrected": AMBER,
    "conflicted": VIOLET,
    "inference": BLUE,
    "not verified": DIM,
    "rejected": RED,
}

CHAR_W_FACTOR = 0.602  # DejaVu Sans Mono advance width / point size


class Panel:
    """A text canvas laid out on a monospace grid."""

    def __init__(self, cols: int, rows: int, font_size: int = 15, title: str = "scry"):
        self.cols = cols
        self.rows = rows
        self.font_size = font_size
        self.title = title
        self.cell_w = font_size * CHAR_W_FACTOR
        self.line_h = round(font_size * 1.62)
        self.pad_x = 24
        self.pad_y = 20
        self.head_h = 38
        self.width = round(self.cols * self.cell_w + self.pad_x * 2)
        self.height = self.head_h + self.rows * self.line_h + self.pad_y * 2
        self.cell: dict[tuple[int, int], tuple[str, tuple[int, int, int]]] = {}

    def put(self, row: int, col: int, text: str, colour=FG) -> int:
        """Write text starting at (row, col). Returns the next free column."""
        for offset, ch in enumerate(text):
            self.cell[(row, col + offset)] = (ch, colour)
        return col + len(text)

    def render(self) -> Image.Image:
        img = Image.new("RGB", (self.width, self.height), BG)
        draw = ImageDraw.Draw(img)

        draw.rectangle([0, 0, self.width, self.head_h], fill=BG_HEAD)
        for i, dot in enumerate(((200, 100, 100), (200, 175, 100), (130, 180, 130))):
            cx = 22 + i * 18
            draw.ellipse([cx - 5, self.head_h // 2 - 5, cx + 5, self.head_h // 2 + 5], fill=(dot[0] // 2, dot[1] // 2, dot[2] // 2))
        title_font = ImageFont.truetype(FONT_MONO, self.font_size)
        draw.text(
            (self.width // 2, self.head_h // 2),
            self.title,
            font=title_font,
            fill=DIM,
            anchor="mm",
        )

        font = ImageFont.truetype(FONT_MONO, self.font_size)
        for (row, col), (ch, colour) in self.cell.items():
            if ch == " ":
                continue
            x = self.pad_x + col * self.cell_w
            y = self.head_h + self.pad_y + row * self.line_h
            draw.text((x, y), ch, font=font, fill=colour)

        draw.rectangle([0, 0, self.width - 1, self.height - 1], outline=BORDER)
        return img

    def to_svg(self) -> str:
        """Emit SVG with real text elements, so the panel stays selectable and sharp."""
        s = self.font_size
        lines_of_text: list[str] = []
        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}" role="img">',
            f'<rect width="{self.width}" height="{self.height}" rx="8" fill="#0B0D10"/>',
            f'<rect width="{self.width}" height="{self.head_h}" rx="8" fill="#12151A"/>',
            f'<rect y="{self.head_h - 8}" width="{self.width}" height="8" fill="#12151A"/>',
        ]
        for i in range(3):
            cx = 22 + i * 18
            parts.append(
                f'<circle cx="{cx}" cy="{self.head_h // 2}" r="5" fill="#2A2F37"/>'
            )
        parts.append(
            f'<text x="{self.width // 2}" y="{self.head_h // 2 + 5}" fill="#6E7784" '
            f'font-family="DejaVu Sans Mono, ui-monospace, monospace" font-size="{s}" '
            f'text-anchor="middle">{self.title}</text>'
        )

        # Group cells into runs of equal colour on each row.
        by_row: dict[int, list[tuple[int, str, tuple[int, int, int]]]] = {}
        for (row, col), (ch, colour) in self.cell.items():
            by_row.setdefault(row, []).append((col, ch, colour))

        for row, cells in sorted(by_row.items()):
            cells.sort()
            y = self.head_h + self.pad_y + row * self.line_h + s
            run_start = 0
            while run_start < len(cells):
                colour = cells[run_start][2]
                run_end = run_start
                while run_end + 1 < len(cells) and cells[run_end + 1][2] == colour:
                    run_end += 1
                col0 = cells[run_start][0]
                chunk = "".join(c[1] for c in cells[run_start : run_end + 1])
                if chunk.strip():
                    x = self.pad_x + col0 * self.cell_w
                    hexcol = "#%02x%02x%02x" % colour
                    esc = (
                        chunk.replace("&", "&amp;")
                        .replace("<", "&lt;")
                        .replace(">", "&gt;")
                    )
                    parts.append(
                        f'<text x="{x:.1f}" y="{y:.1f}" fill="{hexcol}" '
                        f'font-family="DejaVu Sans Mono, ui-monospace, SFMono-Regular, monospace" '
                        f'font-size="{s}" xml:space="preserve">{esc}</text>'
                    )
                    lines_of_text.append(chunk)
                run_start = run_end + 1

        parts.append(
            f'<rect x="0.5" y="0.5" width="{self.width - 1}" height="{self.height - 1}" '
            f'rx="8" fill="none" stroke="#262C35"/>'
        )
        parts.append("</svg>")
        return "\n".join(parts)


def badge(panel: Panel, row: int, col: int, word: str) -> None:
    """Write a status word in its lane colour, bracketed and faint."""
    colour = STATUS_COLOUR[word]
    panel.put(row, col, "│", BORDER)
    panel.put(row, col + 1, " ", FG)
    panel.put(row, col + 2, word, colour)


# ---------------------------------------------------------------- problem panel

def build_problem() -> Panel:
    p = Panel(cols=92, rows=14, title="without scry")
    r = 0
    p.put(r, 0, "> ", DIM); p.put(r, 2, "research the US grid battery market", FG); r += 2

    body = [
        ("Grid-scale battery storage is now the largest", FG),
        ("source of new US generating capacity, and costs", FG),
        ("have fallen 89% since 2010. The industry says", FG),
        ("storage is already cheaper than new gas peakers.", FG),
    ]
    for text, colour in body:
        p.put(r, 0, text, colour); r += 1

    r += 1
    p.put(r, 0, "3 citations. All three links resolve. All three are wrong.", FAINT); r += 1
    p.put(r, 0, "No link checker on earth will catch this.", FAINT); r += 1
    r += 1
    p.put(r, 0, "  the figure is behind-the-meter-inclusive", RED)
    p.put(r, 70, "\u00d7", RED); r += 1
    p.put(r, 0, "  89% traces to a 2019 projection, not a measurement", RED)
    p.put(r, 70, "\u00d7", RED); r += 1
    p.put(r, 0, "  the price comparison drops the 4-hour duration constraint", RED)
    p.put(r, 70, "\u00d7", RED)
    return p


# ---------------------------------------------------------------- solved panel

def build_solved() -> Panel:
    p = Panel(cols=92, rows=15, title="with scry")
    r = 0
    p.put(r, 0, "> ", DIM); p.put(r, 2, "same question, same three claims", FG); r += 2

    rows = [
        ("Battery storage now supplies the largest share of new", "limited",
         "utility-scale only — excludes behind-the-meter"),
        ("Storage costs fell 89% 2010–2023", "not verified",
         "traces to a 2019 projection, not a measured series"),
        ("\"Storage is cheaper than new gas peakers\"", "rejected",
         "the circulating comparison prices 2-hour systems"),
        ("4-hour systems dominate new US deployments", "confirmed",
         "EIA 2025-01, Table 3, duration column"),
    ]

    for claim, status, note in rows:
        p.put(r, 0, claim, FG); r += 1
        p.put(r, 2, "└", FAINT); p.put(r, 4, " ", FG)
        p.put(r, 5, status, STATUS_COLOUR[status])
        p.put(r, 5 + len(status) + 3, "·  " + note, FAINT)
        r += 2

    p.put(r, 0, "sort key  independence → tier → recency → decision-relevance", FAINT)
    return p


# ---------------------------------------------------------------- sorting gif

def build_gif() -> list[Image.Image]:
    """Six frames: claims arrive, then snap into two lanes, then the footer appears."""
    W, H = 980, 372
    title_h = 38
    mono = ImageFont.truetype(FONT_MONO, 14)
    mono_b = ImageFont.truetype(FONT_MONO_BOLD, 14)
    small = ImageFont.truetype(FONT_MONO, 12)
    big = ImageFont.truetype(FONT_MONO_BOLD, 18)

    cw = 14 * CHAR_W_FACTOR

    unranked = [
        ("C-001", "US storage capacity doubled 2023→2024", "confirmed"),
        ("C-002", "Storage leads new capacity additions", "limited"),
        ("C-003", "Costs fell 89% 2010–2023", "not verified"),
        ("C-004", "Storage now cheaper than gas peakers", "rejected"),
        ("C-005", "4-hour systems dominate deployments", "confirmed"),
        ("C-006", "Lithium prices drove the 2022 cost rise", "conflicted"),
    ]

    def label(draw, xy, text, font, fill):
        draw.text(xy, text, font=font, fill=fill)

    def base():
        img = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, W, title_h], fill=BG_HEAD)
        for i in range(3):
            cx = 22 + i * 18
            d.ellipse([cx - 5, title_h // 2 - 5, cx + 5, title_h // 2 + 5], fill=(42, 47, 55))
        d.text((W // 2, title_h // 2), "claims arrive · the sort key was locked before any source was gathered",
               font=small, fill=DIM, anchor="mm")
        d.rectangle([0, 0, W - 1, H - 1], outline=BORDER)
        return img, d

    frames = []

    # Frame 0..2 — claims arriving, one at a time, with a spinner-ish cursor
    for n in (2, 4, 6):
        img, d = base()
        label(d, (24, 52), "EVIDENCE REGISTER", small, FAINT)
        y = 76
        for cid, claim, status in unranked[:n]:
            d.text((24, y), cid, font=mono, fill=FAINT)
            d.text((24 + 7 * cw, y), claim, font=mono, fill=FG)
            d.text((W - 190, y), status, font=small, fill=STATUS_COLOUR[status])
            y += 26
        frames.append(img)

    # Frame 3..5 — sorted into two lanes
    lane1 = [c for c in unranked if c[2] == "confirmed"]
    lane2 = [c for c in unranked if c[2] != "confirmed"]

    for reveal in (0, 2, 4):
        img, d = base()
        label(d, (24, 52), "SPINE — ordered by the locked key", small, FAINT)
        y = 76
        shown = 0
        for cid, claim, status in lane1 + lane2:
            if shown >= reveal + 2:
                break
            arrow = "1" if status == "confirmed" else "2"
            d.rectangle([24, y - 3, 38, y + 15], outline=STATUS_COLOUR[status])
            d.text((28, y - 1), arrow, font=small, fill=STATUS_COLOUR[status])
            d.text((48, y), cid, font=mono, fill=FAINT)
            d.text((48 + 7 * cw, y), claim, font=mono, fill=FG)
            d.text((W - 190, y), status, font=small, fill=STATUS_COLOUR[status])
            shown += 1
            y += 26
        if reveal >= 4:
            d.text((24, H - 56), "sort key: independence → tier → recency → decision-relevance",
                   font=small, fill=FAINT)
            d.text((24, H - 34), "fixed at stage 4, 09:14 · never reordered after evidence arrived",
                   font=small, fill=FAINT)
        frames.append(img)

    return frames


def main() -> None:
    problem = build_problem()
    (OUT / "terminal-problem.svg").write_text(problem.to_svg())
    problem.render().save(OUT / "terminal-problem.png")

    solved = build_solved()
    (OUT / "terminal-solved.svg").write_text(solved.to_svg())
    solved.render().save(OUT / "terminal-solved.png")

    frames = build_gif()
    frames[0].save(
        OUT / "demo-sorting.gif",
        save_all=True,
        append_images=frames[1:],
        duration=[900, 900, 900, 1400, 1400, 2600],
        loop=0,
        optimize=True,
        disposal=2,
    )
    print("wrote terminal-problem.svg/.png, terminal-solved.svg/.png, demo-sorting.gif")


if __name__ == "__main__":
    main()
