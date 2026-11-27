#!/usr/bin/env python3
"""Render entry.png for news-image-20261126 v2.

One image summing up Thursday 26 November 2026: a header naming the
day, three lead stories, and a 47-item UTC timeline, 50 stories total.
Written fresh for this entry; renders with Pillow only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
MONO_B = os.path.join(FONT_DIR, "DejaVuSansMono-Bold.ttf")
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")

PAPER = (247, 243, 232)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
GOLD = (232, 180, 74)
CARD = (255, 255, 255)
BORDER = (201, 194, 174)
MUTED = (90, 86, 76)

REGION_COLORS = {
    "AMERICAS": (31, 111, 139),
    "EUROPE": (46, 94, 170),
    "MIDEAST": (179, 84, 30),
    "ASIA": (108, 74, 176),
    "TECH": (15, 118, 110),
    "SPORT": (21, 128, 61),
    "WORLD": (87, 83, 78),
}

# The three lead stories: the day's most consequential news.
LEADS = [
    {
        "kicker": "TRADE",
        "color": (31, 111, 139),
        "headline": "US tariffs on 14 economies draw fire",
        "body": "China and the EU call the levies — China 20%, EU 15% — 'unacceptable'.",
        "icon": "tariffs",
    },
    {
        "kicker": "EGYPT",
        "color": (179, 84, 30),
        "headline": "31 dead as Cairo tanker fire engulfs Ring Road",
        "body": "A tanker crashes on the Ring Road; the fire kills 31 and injures 20+.",
        "icon": "fire",
    },
    {
        "kicker": "THANKSGIVING",
        "color": (21, 128, 61),
        "headline": "Storm halts a century of parades",
        "body": "The 100th Macy's parade moves to Saturday — a first in its history — as 900,000+ lose power.",
        "icon": "storm",
    },
]

# The rest of the day, hour by hour, all times UTC.
# (time, region, one-line story)
TIMELINE = [
    ("00:12", "ASIA", "Asian chip stocks rebound after the Wall Street rout: Kioxia +12.6%, SoftBank +7.3%."),
    ("00:41", "WORLD", "Earth tops 2°C above pre-industrial for a sixth straight day — a first on record."),
    ("01:03", "AMERICAS", "Nor'easter bears down on New York; gusts to 60 mph forecast for Thanksgiving."),
    ("01:47", "ASIA", "Pakistan's first astronaut boards China's Tiangong space station."),
    ("02:15", "ASIA", "Wildfires raze homes across a tenth of Australia's Flinders Island."),
    ("02:58", "MIDEAST", "Iran says Israel is trying to drag the US into war with a chemical-weapons claim."),
    ("03:20", "ASIA", "Blast at Bangkok's Bangchak refinery injures nine."),
    ("03:55", "AMERICAS", "US inflation hits 3.8% on the Fed's PCE gauge; a December rate rise is back in play."),
    ("04:30", "EUROPE", "EU summit opens in Brussels, split over a €45bn loan for Ukraine."),
    ("05:10", "MIDEAST", "Houthis strike Saudi Arabia's Jazan refinery; one worker killed, operations halted."),
    ("05:48", "ASIA", "Flooded illegal gold mine in Bogor: 13 dead, 13 trapped 100 metres down."),
    ("06:22", "MIDEAST", "Saudi-led coalition intercepts Houthi drones and missiles over Jeddah and Riyadh."),
    ("06:55", "EUROPE", "Russian missiles hit a Kyiv shopping centre; seven wounded as 113 drones fly overnight."),
    ("07:05", "EUROPE", "US court finds Huawei guilty of violating Iran sanctions and stealing IP."),
    ("07:31", "MIDEAST", "Israeli strikes kill nine in Gaza overnight — a third straight night despite the ceasefire."),
    ("08:05", "EUROPE", "UK net migration falls to 77,000, the lowest since 1997 outside the pandemic."),
    ("08:40", "ASIA", "India urges the US to settle the tariff dispute as trade talks resume."),
    ("09:15", "MIDEAST", "Blast near a tanker west of Dubai; Iran's Guards claim a mine hit a supertanker at Hormuz."),
    ("09:30", "AMERICAS", "Trump urges Putin to pull back 'military aggression' after NATO talks."),
    ("09:52", "EUROPE", "Germany arrests two Iraqi suspects over a plot to attack synagogues."),
    ("10:20", "ASIA", "Hong Kong warns against 'disorder' on the anniversary of a fire that killed 168."),
    ("10:58", "WORLD", "DR Congo Ebola cases pass 12,000; deaths reach 5,904 in the fastest-growing outbreak."),
    ("11:35", "AMERICAS", "China, the EU and allies call new US tariffs 'unacceptable' as trade tensions flare."),
    ("12:10", "EUROPE", "EU split: 24 of 27 back the €45bn Ukraine loan, but no final deal; talks resume in December."),
    ("13:05", "EUROPE", "Ukraine hits a Russian airbase, damaging five jets."),
    ("13:18", "MIDEAST", "Houthi-claimed strikes hit Saudi Arabia's Ras Tanura refinery; coalition hits Sanaa in reply."),
    ("13:52", "EUROPE", "France and Germany move to shield the EU budget and Ukraine aid ahead of the 2027 vote."),
    ("14:26", "AMERICAS", "Judge strikes down Trump's latest birthright-citizenship restrictions."),
    ("14:59", "TECH", "Nvidia's AA rating put on CreditWatch after board turmoil; shares sit near $149."),
    ("15:05", "WORLD", "Bird flu kills a Washington dairy worker — the first death tied to infected cattle."),
    ("15:33", "SPORT", "Thanksgiving NFL triple-header: Bears–Lions, Eagles–Cowboys, Chiefs–Bills."),
    ("16:08", "ASIA", "Indonesia resumes the search for 13 miners trapped in the flooded Bogor pit."),
    ("16:41", "EUROPE", "Lithuania urges the EU to brand Russia's GRU a terrorist organisation."),
    ("17:15", "MIDEAST", "Iranian drone attack in Kuwait kills two Italian technicians, Italy says."),
    ("17:48", "AMERICAS", "Haiti police and 2,500 Salvadoran troops retake streets of Port-au-Prince; 20 dead."),
    ("18:05", "TECH", "US tightens chip export controls, threatening Chinese AI development."),
    ("18:22", "EUROPE", "Ukraine says its laser downed a Russian drone — a claimed world first."),
    ("18:57", "AMERICAS", "Thanksgiving dinner costs $58.63 for ten — the first rise since 2022."),
    ("19:31", "WORLD", "Nigeria's Dangote refinery shares to list on 1 December."),
    ("20:05", "EUROPE", "Zelenskyy warns Russia is readying a new massive strike on the power grid."),
    ("20:38", "EUROPE", "Russian drone briefly enters Polish airspace — a second NATO incursion in four days."),
    ("21:12", "MIDEAST", "Israeli judges urge prosecutors to drop the bribery case against Netanyahu."),
    ("21:47", "AMERICAS", "Pope Leo XIV marks Thanksgiving and calls the arms race 'an utterly treacherous trap'."),
    ("22:20", "ASIA", "Kenya's High Court halts work on a US-backed quarantine site."),
    ("22:55", "SPORT", "Fan clashes in Batumi as Besiktas face Hapoel; a banner sparks the trouble."),
    ("23:30", "ASIA", "Lima zoo welcomes twin meerkat pups in a conservation first."),
    ("23:58", "WORLD", "Gold nears $3,600 and Brent nears $95 as Gulf shipping fears lift prices."),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(draw, kind, x, y, s):
    """Small geometric pictogram for a lead card."""
    if kind == "tariffs":
        # three bars + a percent sign
        draw.rectangle([x, y + s - 14, x + 10, y + s], fill=(31, 111, 139))
        draw.rectangle([x + 14, y + s - 24, x + 24, y + s], fill=(31, 111, 139))
        draw.rectangle([x + 28, y + s - 34, x + 38, y + s], fill=(31, 111, 139))
        draw.text((x + 48, y + 2), "%", font=font(SANS_B, 34), fill=(31, 111, 139))
    elif kind == "fire":
        # flame: layered triangles
        draw.polygon([(x + 22, y), (x + 40, y + s), (x + 4, y + s)], fill=(217, 119, 6))
        draw.polygon([(x + 22, y + 12), (x + 34, y + s), (x + 10, y + s)], fill=(220, 38, 38))
        draw.polygon([(x + 22, y + 22), (x + 29, y + s), (x + 15, y + s)], fill=(253, 224, 71))
    elif kind == "storm":
        # cloud + rain + balloon
        draw.ellipse([x, y + 6, x + 26, y + 26], fill=(100, 116, 139))
        draw.ellipse([x + 16, y, x + 46, y + 26], fill=(100, 116, 139))
        draw.ellipse([x + 34, y + 8, x + 56, y + 28], fill=(100, 116, 139))
        for i, rx in enumerate((x + 8, x + 24, x + 40)):
            draw.line([(rx, y + 32), (rx - 4, y + 40)], fill=(59, 130, 246), width=3)
        draw.ellipse([x + 62, y + 2, x + 86, y + 26], outline=(220, 38, 38), width=3)


def main():
    assert len(LEADS) == 3, len(LEADS)
    assert len(TIMELINE) == 47, len(TIMELINE)
    assert len(LEADS) + len(TIMELINE) == 50

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header band ----
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.rectangle([0, 96, W, 100], fill=GOLD)
    d.text((28, 8), "THE WORLD IN ONE DAY", font=font(SERIF_B, 40), fill=(255, 255, 255))
    d.text((28, 56), "50 STORIES, ONE THURSDAY — ALL TIMES UTC",
           font=font(SANS_B, 18), fill=GOLD)
    d.text((28, 76), "THURSDAY 26 NOVEMBER 2026", font=font(SANS_B, 19), fill=(255, 255, 255))
    d.text((W - 28 - 210, 76), "50 STORIES", font=font(SANS_B, 19), fill=GOLD)

    # ---- lead label ----
    d.text((28, 108), "THE DAY'S THREE BIG STORIES", font=font(SANS_B, 14), fill=MUTED)

    # ---- lead cards ----
    card_y, card_h = 128, 134
    card_w = 315
    gap = 12
    for i, lead in enumerate(LEADS):
        x0 = 28 + i * (card_w + gap)
        x1 = x0 + card_w
        d.rectangle([x0, card_y, x1, card_y + card_h], fill=CARD, outline=BORDER, width=1)
        d.rectangle([x0, card_y, x1, card_y + 6], fill=lead["color"])
        draw_icon(d, lead["icon"], x0 + 14, card_y + 12, 30)
        d.text((x0 + 104, card_y + 14), lead["kicker"], font=font(SANS_B, 12), fill=lead["color"])
        head_lines = wrap(d, lead["headline"], font(SANS_B, 17), card_w - 28)
        hy = card_y + 54
        for line in head_lines[:2]:
            d.text((x0 + 14, hy), line, font=font(SANS_B, 17), fill=INK)
            hy += 21
        body_lines = wrap(d, lead["body"], font(SANS, 12), card_w - 28)
        by = hy + 4
        for line in body_lines[:2]:
            d.text((x0 + 14, by), line, font=font(SANS, 12), fill=(51, 51, 51))
            by += 15

    # ---- timeline label ----
    d.text((28, 270), "THE DAY, HOUR BY HOUR — ALL TIMES UTC",
           font=font(SANS_B, 14), fill=MUTED)
    d.line([(28, 290), (W - 28, 290)], fill=BORDER, width=1)

    # ---- timeline, two columns, adaptive type size ----
    col_w = 476
    col_x = [28, 524]
    text_x_offset = 116  # time (46) + gap + tag chip (62) + gap
    text_w = col_w - text_x_offset
    top = 298
    bottom = 990
    budget = bottom - top
    left = TIMELINE[:24]
    right = TIMELINE[24:]

    for size, lh in ((12, 15), (11, 14)):
        f_time = font(MONO_B, size)
        f_tag = font(SANS_B, 9)
        f_txt = font(SANS, size)
        rows = []
        for col in (left, right):
            col_rows = []
            for t, region, story in col:
                lines = wrap(d, story, f_txt, text_w)
                col_rows.append((t, region, story, lines))
            rows.append(col_rows)
        need = max(
            sum(max(1, len(r[3])) * lh + 2 for r in col_rows) for col_rows in rows
        )
        if need <= budget:
            break
    else:
        raise SystemExit(f"timeline does not fit: need {need}px, budget {budget}px")

    for ci, col_rows in enumerate(rows):
        x = col_x[ci]
        y = top
        for t, region, story, lines in col_rows:
            d.text((x, y), t, font=f_time, fill=INK)
            tag = region
            tw = d.textlength(tag, font=f_tag) + 10
            d.rounded_rectangle([x + 48, y, x + 48 + tw, y + 13], radius=6,
                                fill=REGION_COLORS[region])
            d.text((x + 53, y + 1), tag, font=f_tag, fill=(255, 255, 255))
            ty = y
            for line in lines:
                d.text((x + text_x_offset, ty), line, font=f_txt, fill=(38, 38, 38))
                ty += lh
            y += max(1, len(lines)) * lh + 2

    # ---- footer ----
    d.line([(28, 996), (W - 28, 996)], fill=BORDER, width=1)
    d.text((28, 1004), "50 STORIES  •  REPORTED 26 NOVEMBER 2026  •  ALL TIMES UTC",
           font=font(SANS_B, 12), fill=MUTED)
    d.text((W - 28 - 300, 1004), "SOURCES: WIRE & AGENCY REPORTS",
           font=font(SANS, 12), fill=MUTED)

    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    counts = {}
    for _, region, _ in TIMELINE:
        counts[region] = counts.get(region, 0) + 1
    print(f"saved {OUT} {size} bytes ({size/1024:.1f} KiB), {img.size[0]}x{img.size[1]}")
    print(f"stories: leads {len(LEADS)} + timeline {len(TIMELINE)} = {len(LEADS)+len(TIMELINE)}")
    print(f"region counts (timeline): {counts}")
    print(f"timeline rows: left {len(left)}, right {len(right)}; height used {need}px of {budget}px budget")


if __name__ == "__main__":
    main()
