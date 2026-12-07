"""Compose the 6 December 2026 front page from the four text-free panels.

``panels.png`` (1600x1600) holds the four illustrations in a 2x2 grid
with no words on them.  This script cuts out the four quadrants and lays
them out as a newspaper front page:

* a paper-coloured sheet with the masthead THE WORLD TODAY and the date
  SUNDAY · 6 DECEMBER 2026,
* the four pictures in a 2x2 grid, each cropped to a wide frame,
* a dark caption bar under each picture naming the story it shows.

The result is saved as ``entry.png`` (JPEG bytes, which the competition
accepts under that name) and kept under the 1 MiB limit.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PANELS = os.path.join(HERE, "panels.png")
OUTPUT = os.path.join(HERE, "entry.png")

PAGE = 1024
MARGIN = 24
GUTTER = 16
HEADER_HEIGHT = 150
CAPTION_HEIGHT = 62
PAPER = (245, 240, 225)
INK = (20, 20, 20)
BAR = (26, 26, 26)
CAPTION_INK = (245, 245, 240)
RULE = (90, 80, 60)

# The four stories, in reading order: top-left, top-right, bottom-left,
# bottom-right.  Each caption names the place and the event of the day.
CAPTIONS = [
    "FORT HOOD — HASAN EXECUTED BY FIRING SQUAD",
    "PAKISTAN — 8 HOSTAGES KILLED AT REKO DIQ MINE",
    "RIYADH — HOUTHI MISSILE DOWNED; TOWER THREATENED",
    "MI6 CHIEF — 600,000 RUSSIAN TROOPS KILLED IN UKRAINE",
]

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
MASTHEAD_FONT = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
DATE_FONT = os.path.join(FONT_DIR, "DejaVuSans.ttf")
CAPTION_FONT = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def load_font(path, size):
    """Load a TrueType font, falling back to PIL's built-in bitmap font."""
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


def centre_crop(image, target_w, target_h):
    """Crop ``image`` to the target aspect ratio, keeping the middle."""
    w, h = image.size
    target_ratio = target_w / target_h
    ratio = w / h
    if ratio > target_ratio:
        new_w = int(h * target_ratio)
        left = (w - new_w) // 2
        box = (left, 0, left + new_w, h)
    else:
        new_h = int(w / target_ratio)
        top = (h - new_h) // 2
        box = (0, top, w, top + new_h)
    return image.crop(box).resize((target_w, target_h), Image.LANCZOS)


def wrap_caption(draw, text, font, max_width):
    """Wrap ``text`` into lines that fit ``max_width`` pixels."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_masthead(draw):
    """Draw the paper's name, the date line and the rules under them."""
    masthead = load_font(MASTHEAD_FONT, 62)
    date_font = load_font(DATE_FONT, 22)

    title = "THE WORLD TODAY"
    title_w = draw.textlength(title, font=masthead)
    draw.text(((PAGE - title_w) / 2, 26), title, font=masthead, fill=INK)

    # A double rule under the masthead, then the date centred below it.
    draw.line([(MARGIN, 104), (PAGE - MARGIN, 104)], fill=RULE, width=3)
    draw.line([(MARGIN, 110), (PAGE - MARGIN, 110)], fill=RULE, width=1)

    dateline = "SUNDAY · 6 DECEMBER 2026"
    date_w = draw.textlength(dateline, font=date_font)
    draw.text(((PAGE - date_w) / 2, 120), dateline, font=date_font, fill=INK)


def main():
    sheet = Image.open(PANELS).convert("RGB")
    half = sheet.size[0] // 2
    quadrants = [
        sheet.crop((0, 0, half, half)),
        sheet.crop((half, 0, sheet.size[0], half)),
        sheet.crop((0, half, half, sheet.size[1])),
        sheet.crop((half, half, sheet.size[0], sheet.size[1])),
    ]

    page = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(page)
    draw_masthead(draw)

    grid_top = HEADER_HEIGHT + MARGIN
    grid_height = PAGE - MARGIN - grid_top
    cell_w = (PAGE - 2 * MARGIN - GUTTER) // 2
    cell_h = (grid_height - GUTTER) // 2
    picture_h = cell_h - CAPTION_HEIGHT

    caption_font = load_font(CAPTION_FONT, 19)

    for index, quadrant in enumerate(quadrants):
        row, col = divmod(index, 2)
        x = MARGIN + col * (cell_w + GUTTER)
        y = grid_top + row * (cell_h + GUTTER)

        picture = centre_crop(quadrant, cell_w, picture_h)
        page.paste(picture, (x, y))
        # A thin ink frame keeps each picture distinct from the paper.
        draw.rectangle([x, y, x + cell_w - 1, y + picture_h - 1],
                       outline=INK, width=2)

        bar_y = y + picture_h
        draw.rectangle(
            [x, bar_y, x + cell_w, bar_y + CAPTION_HEIGHT], fill=BAR
        )
        lines = wrap_caption(
            draw, CAPTIONS[index], caption_font, cell_w - 20
        )
        text_y = bar_y + 8
        for line in lines[:3]:
            draw.text((x + 10, text_y), line, font=caption_font,
                      fill=CAPTION_INK)
            text_y += 22

    # JPEG bytes under the entry.png name keep the file well under 1 MiB.
    page.save(OUTPUT, format="JPEG", quality=88)
    size = os.path.getsize(OUTPUT)
    print(f"wrote {OUTPUT}: {page.size[0]}x{page.size[1]}, {size} bytes")
    if size > 1048576:
        raise SystemExit(f"error: {OUTPUT} exceeds the 1 MiB limit")


if __name__ == "__main__":
    main()
