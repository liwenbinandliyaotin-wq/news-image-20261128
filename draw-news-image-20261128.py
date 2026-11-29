# Draws the 28 Nov 2026 news image: a 1024x1024 PNG newspaper front page.
# Six stories of Saturday 28 November 2026, each verified against reporting
# dated 28 Nov 2026 (The Hindu, NDTV, WION, Al Jazeera, Dawn, Qatar Tribune).
# Layout: masthead + dateline, then a 2x3 grid of story cards.
import os
from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
PAPER = (248, 246, 240)
INK = (18, 22, 30)
MASTHEAD_BG = (12, 28, 58)
ACCENT = (178, 34, 34)
MUTED = (96, 100, 110)
CARD = (255, 255, 255)
EDGE = (214, 216, 222)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


def bold(size):
    return font("DejaVuSans-Bold.ttf", size)


def plain(size):
    return font("DejaVuSans.ttf", size)


def wrap(text, fnt, width):
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if fnt.getlength(trial) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


STORIES = [
    {
        "tag": "TAIWAN",
        "colour": (178, 34, 34),
        "title": "Taiwan votes; Taipei mayor re-elected",
        "body": "KMT's Chiang Wan-an wins again in Taipei as China flies warplanes around the island.",
    },
    {
        "tag": "ISRAEL",
        "colour": (120, 40, 140),
        "title": "Netanyahu offers rival rotating premiership",
        "body": "Rotation deal proposed; rival Eisenkot would serve as prime minister first.",
    },
    {
        "tag": "AFGHANISTAN",
        "colour": (178, 34, 34),
        "title": "School blast kills 10, wounds 110",
        "body": "Explosion at a school in Kunar province in eastern Afghanistan.",
    },
    {
        "tag": "MYANMAR",
        "colour": (0, 110, 110),
        "title": "Airstrikes kill at least 30",
        "body": "Military strikes hit a wedding venue and a market, witnesses say.",
    },
    {
        "tag": "USA",
        "colour": (0, 110, 60),
        "title": "US disables ship breaching Iran blockade",
        "body": "US forces stop a vessel trying to breach the naval blockade on Iranian ports.",
    },
    {
        "tag": "ALBANIA",
        "colour": (178, 34, 34),
        "title": "Tirana protests turn violent",
        "body": "Thousands demand PM Rama resign on Independence Day; tear gas, petrol bombs, 8 hurt.",
    },
]


def draw_card(d, x, y, w, h, story):
    d.rounded_rectangle([x, y, x + w, y + h], radius=16,
                        fill=CARD, outline=EDGE, width=2)
    d.ellipse([x + 22, y + 22, x + 36, y + 36], fill=story["colour"])
    d.text((x + 48, y + 16), story["tag"], font=bold(22), fill=story["colour"])
    inner = w - 44
    yy = y + 56
    for line in wrap(story["title"], bold(28), inner)[:2]:
        d.text((x + 22, yy), line, font=bold(28), fill=INK)
        yy += 37
    yy += 6
    for line in wrap(story["body"], plain(21), inner)[:3]:
        d.text((x + 22, yy), line, font=plain(21), fill=MUTED)
        yy += 29


canvas = Image.new("RGB", (SIZE, SIZE), PAPER)
d = ImageDraw.Draw(canvas)

# Masthead
d.rectangle([0, 0, SIZE, 186], fill=MASTHEAD_BG)
d.rectangle([0, 186, SIZE, 194], fill=ACCENT)
d.text((48, 30), "THE WORLD IN ONE DAY", font=bold(27), fill=(255, 255, 255))
d.text((48, 66), "Saturday, 28 November 2026", font=bold(48), fill=(255, 255, 255))
d.text((48, 134), "Six stories that defined the day — reported 28 Nov 2026",
       font=plain(24), fill=(198, 208, 226))

# Story grid: 2 columns x 3 rows
for i, story in enumerate(STORIES):
    x = 40 + (i % 2) * (462 + 20)
    y = 224 + (i // 2) * (228 + 20)
    draw_card(d, x, y, 462, 228, story)

d.text((48, 984), "Sources: The Hindu · NDTV · WION · Al Jazeera · Dawn · Qatar Tribune",
       font=plain(19), fill=MUTED)

out = os.path.expanduser(
    "~/workspace/make-fun/news-image-20261128-entry/entry.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
canvas.save(out, "PNG", optimize=True)
print(out, os.path.getsize(out), canvas.size)
