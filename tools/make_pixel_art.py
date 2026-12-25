"""Generate original pixel-art sprites for the GitHub Pages site (docs/pixel/).

Maps are hand-authored string grids (rows padded with '.' to equal width).
Inspired by PoE2 HUD proportions/colours, but every pixel here is original
work drawn for this project -- no game assets are extracted or used.

Run:  python tools/make_pixel_art.py
"""

from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "docs" / "pixel"


def render(name: str, rows: list[str], palette: dict[str, str]) -> None:
    width = max(len(r) for r in rows)
    img = Image.new("RGBA", (width, len(rows)), (0, 0, 0, 0))
    px = img.load()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row.ljust(width, ".")):
            if ch == ".":
                continue
            hexcol = palette[ch].lstrip("#")
            px[x, y] = tuple(int(hexcol[i : i + 2], 16) for i in (0, 2, 4)) + (255,)
    OUT.mkdir(parents=True, exist_ok=True)
    img.save(OUT / f"{name}.png")
    print(f"{name}.png {img.size}")


# ---------------------------------------------------------------- flask
FLASK_MAP = [
    ".....KKKK.....",
    "....KCCCCK....",
    "....KCCCCK....",
    ".....KKKK.....",
    "...KGGGGGGK...",
    "..KGWGGGGGGK..",
    "..KGLLLLLLLK..",
    "..KLLLLLLLLK..",
    "..KLLlLLLLlK..",
    "..KLLLLLLLLK..",
    ".KLLlLLLLlLLK.",
    ".KLLLLLLLLLLK.",
    "..KLLlLLlLK...",
    "...KLLLLLK....",
    "....KKKKKK....",
]
FLASK_COMMON = {
    "K": "#14100c",
    "C": "#b08d57",
    "G": "#c9cfd4",
    "W": "#ffffff",
}
render("flask-life", FLASK_MAP, {**FLASK_COMMON, "L": "#c03428", "l": "#7e2119"})
render("flask-mana", FLASK_MAP, {**FLASK_COMMON, "L": "#3565ab", "l": "#1d3a63"})

# ---------------------------------------------------------------- gems
GEM_BODY = [
    ".......OO.......",
    "......OBBO......",
    ".....OBBXYBO....",
    "....OBBXXYXYO...",
    "...OBBXWXXYXYO..",
    "..OBBXXWXXXXYO..",
    "..OBXXWWXXYXYO..",
    ".OBBXXWWXXYBXYO.",
    ".OBBXWWXXYBBXYO.",
    "..OBBXXWXXYXYO..",
    "..OBBXYYYYXYO...",
    "...OBBBBBBXO....",
    "....OBBBBXO.....",
    ".....OBBXO......",
    "......OO........",
]
render("gem-fire", GEM_BODY, {"O": "#3a1c07", "B": "#d95f1e", "X": "#e8762a", "Y": "#ffb347", "W": "#fff3b0"})
render(
    "gem-bolt",
    [
        ".......OO.......",
        "......OBBO......",
        ".....OBBBBYO....",
        "....OBBBYYXYO...",
        "...OBBBYYXXYO...",
        "...OBBYYXXXO....",
        "...OBBYYXXO.....",
        "...OBYYYXO......",
        "...OBYYXXO......",
        "...OBBYXXO......",
        "...OBBYYXXO.....",
        "....OBBBYXO.....",
        ".....OBBXYO.....",
        "......OO........",
    ],
    {"O": "#0a1a33", "B": "#3565ab", "X": "#5b8fd4", "Y": "#ffe14d"},
)
render(
    "gem-frost",
    [
        ".......OO.......",
        "......OCWCO.....",
        ".....OBCWCBO....",
        "....OBBCWCBO....",
        "...OBBBWBBBBO...",
        "..OBBWWWWWBBO...",
        "..OBBBWBBWBCBO..",
        ".OBBCWWWWWCBBBO.",
        ".OBBBBCWBBBBBO..",
        "..OBBBWBBBBO....",
        "..OBBCWWWCBO....",
        "...OBBBBBBO.....",
        "....OBCCBCO.....",
        ".....OBCCO......",
        "......OO........",
    ],
    {"O": "#0d2438", "B": "#2e6fb0", "C": "#9fd4ff", "W": "#ffffff"},
)
render("gem-chaos", GEM_BODY, {"O": "#1c1033", "B": "#6b3fa0", "X": "#57308a", "Y": "#9a6fd0", "W": "#e8d5ff"})

# ---------------------------------------------------------------- currency / items
ORB_BODY = [
    ".....KKKKKK.....",
    "...KKTTTTTTKK...",
    "..KTTTTTTTTTTK..",
    ".KTTWTTTTTTTTK..",
    ".KTTTTTTTTTTTK..",
    "KTTTTTTTTTTTTT K".replace(" ", "K"),
    "KTTTtTTTTTTTTtK.",
    "KTTTTTTttTTTTtK.",
    ".KTTTTTTTTTTtK..",
    ".KTTTTTTTTTTK...",
    "..KTTTTTTTTK....",
    "...KKKKKKKK.....",
]
render("chaos-orb", ORB_BODY, {"K": "#0a0810", "T": "#2b2438", "t": "#17121f", "W": "#d8d2e8"})
render("divine-orb", ORB_BODY, {"K": "#4a2f08", "T": "#e8b93e", "t": "#b97f1e", "W": "#fff3c4"})

render(
    "scroll",
    [
        ".KKKKKKKKKKKKKK.",
        "KWWCCCCCCCCCCCCK",
        "KWCCCCCCCCCCCCCK",
        "KCCCCCCCRCCCCCCK",
        "KCCCCCCCCCCCCCCK",
        "KCCCCCRCCCCCCCCK",
        "KCCCCCCCCCCCCCCK",
        ".KKKKKKKKKKKKKK.",
    ],
    {"K": "#3a2c14", "C": "#e6d7b8", "W": "#f7edd2", "R": "#a52a20"},
)

render(
    "sword",
    [
        "............SS..",
        "...........SSS..",
        "..........SSS...",
        ".........SSs....",
        "........SSs.....",
        ".......SSs......",
        "......SSs.......",
        ".....SSs........",
        "....GGGG........",
        "...KBBBBK.......",
        "...KBBBBK.......",
        "....KBBBK.......",
        ".....KKK........",
    ],
    {"S": "#cfd6dd", "s": "#8a939c", "G": "#e8b93e", "B": "#6b4423", "K": "#14100c"},
)

CHARM_MAP = [
    "..KKKKKKKK..",
    ".KCCCCCCCCK.",
    ".KCWWCCCKCK.",
    ".KCCCCCCCCK.",
    ".KCCKKKKCCK.",
    "KCCCCCCCCCCK",
    "KCCKCCCCKCCK",
    "KCCCCCCCCCCK",
    "KCCCKKKKCCCK",
    ".KCCCCCCCCK.",
    ".KCKKKKKKCK.",
    "..KKKKKKKK..",
]
render(
    "hero",
    [
        ".....KKKKKK......",
        "....KDDDDDDK.....",
        "...KDDDDDDDDK....",
        "...KDDYYDDDK.....",
        "...KDDDDDDDK.....",
        "..KKDDDDDDDDKK...",
        ".KDDCCCCCCCCDDK..",
        ".KDCCCCCCCCCDSK..",
        ".KDCCCCCCCCCDSK..",
        ".KDCCCCCCCCCDDK..",
        "..KCCCCCCCCCKG...",
        "..KCCCCCCCCCK....",
        "...KCCCCCCCK.....",
        "...KCCK.KCCK.....",
        "...KCCK.KCCK.....",
        "...KKK...KKK.....",
    ],
    {"K": "#14100c", "D": "#39424a", "C": "#6b4a2b", "Y": "#e8c987", "S": "#cfd6dd", "G": "#e8b93e"},
)

render(
    "monster",
    [
        ".....KKKKKKKKKKK.......",
        "...KKGGGGGGGGGGGGGKK...",
        "..KGGGGGGGGGGGGGGGGGK..",
        ".KGGGGGGGGGGGGGGGGGGK..",
        ".KGGYYYGGGGGGGGYYYGGK..",
        ".KGGYYYGGGGGGGGYYYGGK..",
        "..KGGGGKKKKKKKKKGGGGK..",
        "..KGGGGKWWKWKWKGGGGK...",
        "...KGGGGGGGGGGGGGGK....",
        ".KKKKKKKKKKKKKKKKKKKK..",
        "KGGGGGGGGGGGGGGGGGGGGK.",
        "KWGGGGGGGGGGGGGGGGGGWK.",
        ".KGGGGGGGGGGGGGGGGGGK..",
        ".KGGGGKTTTTTTTTKGGGGK..",
        "..KGGGKKTTTTTTKKGGGK...",
        "..KGGK..........KGGK...",
        "..KGGK..........KGGK...",
        "..KKKK............KKKK.",
    ],
    {"K": "#14100c", "G": "#7a8a5f", "Y": "#ffe14d", "W": "#e8e2d0", "T": "#4a3220"},
)

render("charm-frost", CHARM_MAP, {"K": "#0d2438", "C": "#2e6fb0", "W": "#9fd4ff"})
render("charm-ember", CHARM_MAP, {"K": "#33150a", "C": "#d95f1e", "W": "#ffb347"})


# ---------------------------------------------------------------- orb glass (procedural)
def orb_glass(size: int = 56) -> None:
    import math

    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = img.load()
    c = (size - 1) / 2
    r = size / 2 - 1
    for y in range(size):
        for x in range(size):
            dx, dy = x - c, y - c
            d = math.hypot(dx, dy)
            if d > r:
                continue
            # specular highlights
            if math.hypot(x - (c - 9), y - (c - 11)) < 4.2 and (x + y) % 2 == 0:
                px[x, y] = (255, 244, 214, 205)
                continue
            if math.hypot(x - (c + 10), y - (c + 12)) < 2.0:
                px[x, y] = (220, 210, 180, 110)
                continue
            # rim ring: lighter on top, darker at bottom
            if d > r - 2.1:
                t = (dy / r + 1) / 2  # 0 top .. 1 bottom
                light = int(215 - 125 * t)
                px[x, y] = (light, int(light * 0.86), int(light * 0.6), 190)
                continue
            # inner shadow arc at bottom
            if d > r - 4.0 and dy > 6:
                px[x, y] = (10, 6, 4, 95)
    OUT.mkdir(parents=True, exist_ok=True)
    img.save(OUT / "orb-glass.png")
    print(f"orb-glass.png {img.size}")


orb_glass()
print("done ->", OUT)
