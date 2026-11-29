# Renders the 28 Nov 2026 news image as a 1024x1024 PNG front page.
#
# Six stories of Saturday 28 November 2026, each checked against reporting
# dated 28 Nov 2026 (The Hindu, NDTV, WION, Al Jazeera, Dawn, Qatar Tribune).
# The page is a masthead plus a two-by-three grid of story cards. Running
# this file rewrites entry.png next to it; main.ts then ships that file.
import os

from PIL import Image, ImageDraw, ImageFont

CANVAS = 1024
BACKGROUND = (248, 246, 240)
TEXT = (18, 22, 30)
BANNER = (12, 28, 58)
RULE = (178, 34, 34)
FADED = (96, 100, 110)
CARD_FILL = (255, 255, 255)
CARD_EDGE = (214, 216, 222)
BANNER_TEXT = (255, 255, 255)
BANNER_SUB = (198, 208, 226)

DEJAVU = "/usr/share/fonts/truetype/dejavu/"


def load(name, size):
    return ImageFont.truetype(DEJAVU + name, size)


def strong(size):
    return load("DejaVuSans-Bold.ttf", size)


def regular(size):
    return load("DejaVuSans.ttf", size)


def text_wrap(text, face, max_width):
    """Split text into lines that fit max_width in the given font."""
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if face.getlength(trial) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


# (section, colour, headline, deck) for each of the day's six stories.
ITEMS = [
    (
        "TAIWAN",
        (178, 34, 34),
        "Taiwan votes; Taipei mayor re-elected",
        "KMT's Chiang Wan-an wins again in Taipei as China flies warplanes around the island.",
    ),
    (
        "ISRAEL",
        (120, 40, 140),
        "Netanyahu offers rival rotating premiership",
        "Rotation deal proposed; rival Eisenkot would serve as prime minister first.",
    ),
    (
        "AFGHANISTAN",
        (178, 34, 34),
        "School blast kills 10, wounds 110",
        "Explosion at a school in Kunar province in eastern Afghanistan.",
    ),
    (
        "MYANMAR",
        (0, 110, 110),
        "Airstrikes kill at least 30",
        "Military strikes hit a wedding venue and a market, witnesses say.",
    ),
    (
        "USA",
        (0, 110, 60),
        "US disables ship breaching Iran blockade",
        "US forces stop a vessel trying to breach the naval blockade on Iranian ports.",
    ),
    (
        "ALBANIA",
        (178, 34, 34),
        "Tirana protests turn violent",
        "Thousands demand PM Rama resign on Independence Day; tear gas, petrol bombs, 8 hurt.",
    ),
]


def paint_banner(draw):
    draw.rectangle([0, 0, CANVAS, 186], fill=BANNER)
    draw.rectangle([0, 186, CANVAS, 194], fill=RULE)
    draw.text((48, 30), "THE WORLD IN ONE DAY", font=strong(27), fill=BANNER_TEXT)
    draw.text((48, 66), "Saturday, 28 November 2026", font=strong(48), fill=BANNER_TEXT)
    draw.text(
        (48, 134),
        "Six stories that defined the day — reported 28 Nov 2026",
        font=regular(24),
        fill=BANNER_SUB,
    )


def paint_card(draw, left, top, width, height, section, colour, headline, deck):
    draw.rounded_rectangle(
        [left, top, left + width, top + height],
        radius=16,
        fill=CARD_FILL,
        outline=CARD_EDGE,
        width=2,
    )
    draw.ellipse([left + 22, top + 22, left + 36, top + 36], fill=colour)
    draw.text((left + 48, top + 16), section, font=strong(22), fill=colour)
    inner = width - 44
    y = top + 56
    for line in text_wrap(headline, strong(28), inner)[:2]:
        draw.text((left + 22, y), line, font=strong(28), fill=TEXT)
        y += 37
    y += 6
    for line in text_wrap(deck, regular(21), inner)[:3]:
        draw.text((left + 22, y), line, font=regular(21), fill=FADED)
        y += 29


def main():
    # One page, one draw context; banner first, cards second, footer last.
    page = Image.new("RGB", (CANVAS, CANVAS), BACKGROUND)
    draw = ImageDraw.Draw(page)
    paint_banner(draw)
    card_w, card_h, gap = 462, 228, 20
    for index, (section, colour, headline, deck) in enumerate(ITEMS):
        col, row = index % 2, index // 2
        left = 40 + col * (card_w + gap)
        top = 224 + row * (card_h + gap)
        paint_card(draw, left, top, card_w, card_h, section, colour, headline, deck)
    draw.text(
        (48, 984),
        "Sources: The Hindu · NDTV · WION · Al Jazeera · Dawn · Qatar Tribune",
        font=regular(19),
        fill=FADED,
    )
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    page.save(target, "PNG", optimize=True)
    print(target, os.path.getsize(target), page.size)


main()
