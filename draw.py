# Draws entry.png: a one-page news summary of Friday 27 November 2026.
# Six stories, each reported that day by at least two news sources
# (AP, Reuters, Kyiv Post, and the day's news roundups). No photos, no
# borrowed art: every icon is drawn here with plain PIL shapes.
# Run: python3 draw.py  ->  writes entry.png (1024x1024).
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (20, 33, 61)
GOLD = (252, 163, 17)
WHITE = (255, 255, 255)
INK = (28, 36, 48)
GREY = (107, 114, 128)
LIGHT = (244, 242, 236)

FONT_DIR = '/usr/share/fonts/truetype/dejavu/'
F_TITLE = ImageFont.truetype(FONT_DIR + 'DejaVuSans-Bold.ttf', 54)
F_SUB = ImageFont.truetype(FONT_DIR + 'DejaVuSans.ttf', 25)
F_TAG = ImageFont.truetype(FONT_DIR + 'DejaVuSans-Bold.ttf', 20)
F_HEAD = ImageFont.truetype(FONT_DIR + 'DejaVuSans-Bold.ttf', 30)
F_BODY = ImageFont.truetype(FONT_DIR + 'DejaVuSans.ttf', 23)

STORIES = [
    {
        'tag': 'EUROPE',
        'color': (30, 64, 175),
        'icon': 'eu',
        'head': 'EU leaders fail to agree €45bn Ukraine loan',
        'body': 'After 12+ hours in Brussels, no deal on the 2028–34 budget or the loan. A decision waits until December.',
    },
    {
        'tag': 'MIDDLE EAST',
        'color': (153, 27, 27),
        'icon': 'drone',
        'head': 'Drone attack in Kuwait kills two Italians',
        'body': 'Two Italian technicians die at an air-defence site. Italy and Kuwait blame Iran; Tehran denies it.',
    },
    {
        'tag': 'MIDDLE EAST',
        'color': (180, 83, 9),
        'icon': 'flame',
        'head': 'Houthi strike hits Saudi Aramco refinery',
        'body': 'An attack on the Jazan refinery kills one worker and halts some operations, raising oil-supply fears.',
    },
    {
        'tag': 'AFRICA',
        'color': (22, 101, 52),
        'icon': 'virus',
        'head': 'Congo Ebola outbreak passes 12,000 cases',
        'body': '12,021 infections and 5,904 deaths so far. Fighting in Ituri is forcing aid responders out.',
    },
    {
        'tag': 'NORTH AMERICA',
        'color': (51, 65, 85),
        'icon': 'storm',
        'head': 'Thanksgiving storms cut power to 600,000',
        'body': 'Outages peak above 900,000 on both US coasts. The Macy’s parade is postponed for the first time.',
    },
    {
        'tag': 'OCEANIA',
        'color': (13, 116, 128),
        'icon': 'ballot',
        'head': 'New Zealand election ends in deadlock',
        'body': 'The ruling coalition holds 65 of 130 seats — one short of a majority. A new centrist party decides.',
    },
]


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ''
    for word in words:
        trial = (cur + ' ' + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s, color):
    """Simple pictogram inside a square of side s at (x, y)."""
    cx, cy = x + s // 2, y + s // 2
    if kind == 'eu':
        import math
        for k in range(8):
            a = math.pi * 2 * k / 8 - math.pi / 2
            px = cx + int(30 * math.cos(a))
            py = cy + int(30 * math.sin(a))
            d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=GOLD)
    elif kind == 'drone':
        d.rectangle([cx - 16, cy - 8, cx + 16, cy + 8], fill=WHITE)
        for dx, dy in ((-26, -16), (26, -16), (-26, 16), (26, 16)):
            d.line([cx, cy, cx + dx, cy + dy], fill=WHITE, width=4)
            d.ellipse([cx + dx - 9, cy + dy - 4, cx + dx + 9, cy + dy + 4], outline=WHITE, width=3)
    elif kind == 'flame':
        d.polygon([(cx, cy - 34), (cx + 26, cy + 6), (cx + 12, cy + 28),
                   (cx - 12, cy + 28), (cx - 26, cy + 6)], fill=(255, 214, 64))
        d.polygon([(cx, cy - 8), (cx + 12, cy + 18), (cx - 12, cy + 18)], fill=(234, 88, 12))
    elif kind == 'virus':
        import math
        for k in range(8):
            a = math.pi * 2 * k / 8
            x1 = cx + int(20 * math.cos(a))
            y1 = cy + int(20 * math.sin(a))
            x2 = cx + int(34 * math.cos(a))
            y2 = cy + int(34 * math.sin(a))
            d.line([x1, y1, x2, y2], fill=WHITE, width=5)
            d.ellipse([x2 - 6, y2 - 6, x2 + 6, y2 + 6], fill=WHITE)
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=WHITE)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=color)
    elif kind == 'storm':
        d.ellipse([cx - 30, cy - 14, cx - 2, cy + 12], fill=WHITE)
        d.ellipse([cx - 12, cy - 24, cx + 18, cy + 6], fill=WHITE)
        d.ellipse([cx + 6, cy - 10, cx + 32, cy + 14], fill=WHITE)
        d.polygon([(cx - 2, cy + 10), (cx + 12, cy + 10), (cx + 2, cy + 26),
                   (cx + 14, cy + 26), (cx - 6, cy + 46), (cx + 2, cy + 28),
                   (cx - 10, cy + 28)], fill=GOLD)
    elif kind == 'ballot':
        d.rectangle([cx - 30, cy - 6, cx + 30, cy + 34], outline=WHITE, width=4)
        d.line([cx - 14, cy - 6, cx + 14, cy - 6], fill=WHITE, width=4)
        d.line([cx - 16, cy - 26, cx - 4, cy - 10], fill=WHITE, width=5)
        d.line([cx - 4, cy - 10, cx + 22, cy - 34], fill=WHITE, width=5)


def main():
    img = Image.new('RGB', (W, H), WHITE)
    d = ImageDraw.Draw(img)

    # Header band.
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.text((28, 18), 'WORLD NEWS', font=F_TAG, fill=GOLD)
    d.text((28, 48), 'Friday, 27 November 2026', font=F_TITLE, fill=WHITE)
    d.text((28, 112), 'Six stories from around the world', font=F_SUB, fill=(215, 220, 230))

    # Story rows.
    top, row_h = 148, 134
    for i, s in enumerate(STORIES):
        y = top + i * row_h
        if i % 2 == 1:
            d.rectangle([0, y, W, y + row_h], fill=LIGHT)
        d.rectangle([28, y + 21, 124, y + 117], fill=s['color'])
        draw_icon(d, s['icon'], 28, y + 21, 96, s['color'])
        tx = 148
        d.text((tx, y + 16), s['tag'], font=F_TAG, fill=s['color'])
        d.text((tx, y + 42), s['head'], font=F_HEAD, fill=INK)
        lines = wrap(d, s['body'], F_BODY, W - tx - 28)
        ly = y + 80
        for line in lines[:2]:
            d.text((tx, ly), line, font=F_BODY, fill=(55, 65, 81))
            ly += 28
        if i < len(STORIES) - 1:
            d.line([28, y + row_h, W - 28, y + row_h], fill=(221, 216, 204), width=2)

    # Footer.
    fy = top + 6 * row_h + 8
    d.text((28, fy), 'Sources: AP, Reuters, Kyiv Post and the day’s news roundups, 27 Nov 2026.',
           font=F_BODY, fill=GREY)
    d.text((28, fy + 30), 'Drawn summary — no photographs.',
           font=F_BODY, fill=GREY)

    img.save('entry.png', 'PNG')
    print('wrote entry.png', img.size)


if __name__ == '__main__':
    main()
