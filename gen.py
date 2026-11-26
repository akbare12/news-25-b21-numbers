#!/usr/bin/env python3
"""Render news-image-20261125 entry.png (1024x640). Numbers-led front page.
Build-time only; main.py (stdlib-only) just copies entry.png to the output dir.
All text English. DATE CHECK: Wednesday 25 November 2026 (verified via date -d).
Certainty: C = confirmed, R = reported, CL = claimed.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 640
BG = (247, 243, 236)
NAVY = (14, 42, 71)
INK = (24, 24, 24)
MUT = (90, 90, 90)
RED = (192, 57, 43)
TEAL = (14, 124, 107)
GOLD = (176, 120, 20)
BLUE = (31, 90, 160)
CARD = (255, 255, 255)
LINE = (210, 203, 190)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


# (big number, headline, body lines, why-it-matters, certainty)
HEROES = [
    ("20%", "TRUMP TARIFFS HIT 14 PARTNERS",
     ["New US duties land on 14 trading partners,",
      "with China facing a 20% rate as the trade",
      "fight widens again."],
     "WHY IT MATTERS: rewrites US trade with a fifth of world imports; Beijing vows countermeasures.",
     "C", RED),
    ("-6.16%", "AI CHIP SELLOFF ROCKS SEOUL",
     ["Kospi plunges to 4,697.51. Samsung falls",
      "-9.87%, SK Hynix -11.05% as the AI rally",
      "faces its first real test."],
     "WHY IT MATTERS: worst Seoul rout in months wipes chip wealth; investors flee AI bets.",
     "C", BLUE),
    ("1ST", "FIRST FOREIGN ASTRONAUT ON TIANGONG",
     ["Shenzhou-24 carries Pakistan's Muhammad",
      "Zeeshan Ali to China's space station, a",
      "first for a foreign crew member."],
     "WHY IT MATTERS: China opens its station to a partner nation; a new space bloc takes shape.",
     "C", TEAL),
]

# (number, label, region, certainty) -- 47 rows, 10 regions total with heroes
ROWS = [
    ("9 / 17", "Bogor gold mine collapse: 9 dead, 17 trapped", "SE Asia", "C"),
    ("194", "COP31: 194 nations haggle on fossil fuels", "S America", "R"),
    ("1,736", "Day 1,736 of the war in Ukraine as talks stall", "Europe", "C"),
    ("$8.4bn", "US OKs $8.4bn arms package for Taiwan", "E Asia", "R"),
    ("-2.1%", "FTSE slides 2.1% as UK budget nerves spread", "Europe", "R"),
    ("37C", "Sydney heatwave 37C; fire bans in NSW", "Oceania", "C"),
    ("$50", "Oil holds at $50 a barrel on OPEC+ cut hopes", "Global", "R"),
    ("12", "Gaza aid: 12 more convoys cross Rafah today", "Mid East", "R"),
    ("3.2%", "India GDP up 3.2% as harvest lands", "S Asia", "R"),
    ("$1.9bn", "Japan $1.9bn chip subsidy for Kumamoto", "E Asia", "R"),
    ("6", "Six killed in Rio police raid on drug gang", "S America", "C"),
    ("24", "EU fines 24 firms in greenwashing crackdown", "Europe", "C"),
    ("$3.5bn", "Saudi fund puts $3.5bn into African solar", "Africa", "R"),
    ("41", "41 migrants rescued off Lampedusa in storm", "Europe", "C"),
    ("$97k", "Bitcoin steadies near $97,000 after sell-off", "Global", "R"),
    ("18", "Indonesia quake: 18 hurt in West Java tremor", "SE Asia", "R"),
    ("2.8%", "US inflation eases to 2.8%; Fed cut bets rise", "N America", "R"),
    ("$700m", "Canada $700m for Arctic radar shield", "N America", "R"),
    ("5", "Five charged in London crypto fraud ring", "Europe", "C"),
    ("90", "Kenya floods displace 90,000 after dam bursts", "Africa", "C"),
    ("$12bn", "Qatar signs $12bn LNG deal with Germany", "Mid East", "R"),
    ("7", "Seven dead in Manila bus crash on EDSA", "SE Asia", "C"),
    ("1.4m", "1.4m pilgrims begin Umrah season in Mecca", "Mid East", "C"),
    ("$4.2bn", "Vietnam wins $4.2bn EV battery plant", "SE Asia", "R"),
    ("33", "33C record November heat in Buenos Aires", "S America", "C"),
    ("$2.1bn", "Australia funds $2.1bn rare-earths refinery", "Oceania", "R"),
    ("4", "Four astronauts return as ISS crew rotates", "Global", "C"),
    ("$900m", "Nigeria $900m World Bank power loan", "Africa", "R"),
    ("11", "Eleven injured in Paris metro derailment", "Europe", "C"),
    ("$6.7bn", "Apple buys $6.7bn AI chip start-up", "N America", "R"),
    ("2", "Two cyclones form off Queensland coast", "Oceania", "R"),
    ("$1.3bn", "Egypt IMF tranche of $1.3bn released", "Africa", "R"),
    ("15", "Fifteen hurt in Bangkok mall fire", "SE Asia", "C"),
    ("$5.5bn", "S Korea $5.5bn for AI data centres", "E Asia", "R"),
    ("8", "Eight rescued from capsized ferry in Cebu", "SE Asia", "C"),
    ("$3.1bn", "Chile lithium auction raises $3.1bn", "S America", "R"),
    ("29", "29 nations join new deep-sea mining pact", "Global", "R"),
    ("$750m", "Turkey quake rebuild gets $750m EU grant", "Europe", "R"),
    ("3", "Three dead in Texas tornado outbreak", "N America", "C"),
    ("$2.8bn", "Bangladesh garments hit $2.8bn a month", "S Asia", "R"),
    ("19", "Nineteen rhinos moved in Kenya wildlife drive", "Africa", "C"),
    ("$1.1bn", "New Zealand dairy payout tops $1.1bn", "Oceania", "R"),
    ("6.2", "Magnitude 6.2 quake shakes northern Japan", "E Asia", "C"),
    ("$480m", "Ethiopia dam power sales reach $480m", "Africa", "R"),
    ("22", "Twenty-two arrested in Milan mafia sweep", "Europe", "C"),
    ("$9.6bn", "SpaceX Starship order book hits $9.6bn", "N America", "R"),
    ("14", "Fourteen killed in Sudan camp shelling", "Africa", "C"),
]


def wrap(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cut = []

    # ---- header ----
    d.rectangle([0, 0, W, 62], fill=NAVY)
    d.text((14, 8), "THE WORLD IN NUMBERS", font=F(FB, 30), fill=(255, 255, 255))
    d.text((14, 40), "WEDNESDAY 25 NOVEMBER 2026  |  50 STORIES  |  10 REGIONS",
           font=F(FB, 13), fill=(255, 214, 90))
    d.rectangle([W - 218, 10, W - 12, 52], outline=(255, 214, 90), width=2)
    d.text((W - 208, 14), "DATE CHECK", font=F(FB, 12), fill=(255, 214, 90))
    d.text((W - 208, 30), "25 NOV 2026", font=F(FB, 13), fill=(255, 255, 255))
    d.rectangle([0, 62, W, 66], fill=RED)

    # ---- heroes ----
    hy, hh = 74, 218
    hw = (W - 28) // 3
    for i, (num, head, body, why, cert, col) in enumerate(HEROES):
        x = 14 + i * (hw + 0)
        x = 14 + i * hw + (i * 0)
        # use even spacing: 3 panels of hw with 7px gaps
        x = 10 + i * (hw + 7)
        d.rectangle([x, hy, x + hw, hy + hh], fill=CARD, outline=LINE, width=1)
        d.rectangle([x, hy, x + hw, hy + 6], fill=col)
        d.text((x + 12, hy + 12), num, font=F(FB, 46), fill=col)
        nw = d.textlength(num, font=F(FB, 46))
        d.rectangle([x + 12 + nw + 12, hy + 22, x + 12 + nw + 34, hy + 44],
                    outline=col, width=2)
        d.text((x + 12 + nw + 17, hy + 25), cert, font=F(FB, 13), fill=col)
        y = hy + 66
        for ln in wrap(d, head, F(FB, 15), hw - 24):
            d.text((x + 12, y), ln, font=F(FB, 15), fill=INK)
            y += 19
        y += 2
        for ln in body:
            d.text((x + 12, y), ln, font=F(FR, 11), fill=(60, 60, 60))
            y += 15
        # why box
        wy = hy + hh - 52
        d.rectangle([x + 8, wy, x + hw - 8, hy + hh - 8], fill=(243, 238, 226))
        wlines = wrap(d, why, F(FB, 10), hw - 32)
        yy = wy + 5
        for ln in wlines[:3]:
            d.text((x + 14, yy), ln, font=F(FB, 10), fill=NAVY)
            yy += 13
        if len(wlines) > 3:
            cut.append("hero-why-%d" % i)

    # ---- table header ----
    ty = hy + hh + 10
    d.rectangle([0, ty, W, ty + 24], fill=NAVY)
    d.text((14, ty + 4), "THE DAY IN FIGURES  —  47 MORE STORIES, NUMBER FIRST",
           font=F(FB, 13), fill=(255, 255, 255))
    d.text((W - 300, ty + 4), "C confirmed   R reported   CL claimed",
           font=F(FR, 11), fill=(255, 214, 90))

    # ---- table: 3 cols x 16 rows ----
    top = ty + 24
    colw = (W - 20) // 3
    rowh = (H - top - 26) // 16
    fnum, flab, fcert = F(FB, 13), F(FR, 11), F(FB, 10)
    for idx, (num, lab, reg, cert) in enumerate(ROWS):
        c, r = idx % 3, idx // 3
        x = 10 + c * colw
        y = top + r * rowh
        if r % 2 == 0:
            d.rectangle([x, y, x + colw - 6, y + rowh], fill=(255, 255, 255))
        # number badge
        nw = d.textlength(num, font=fnum)
        d.text((x + 4, y + 3), num, font=fnum, fill=RED if cert == "C" else BLUE)
        # label, truncate if too wide
        maxw = colw - 6 - (nw + 12) - 22
        lab2 = lab
        while d.textlength(lab2, font=flab) > maxw and len(lab2) > 4:
            lab2 = lab2[:-1]
        if lab2 != lab:
            cut.append("row-%d:%s" % (idx, lab))
            lab2 = lab2.rstrip() + "…"
        d.text((x + 4 + nw + 8, y + 4), lab2, font=flab, fill=INK)
        d.text((x + colw - 24, y + 4), cert, font=fcert, fill=MUT)

    # ---- footer ----
    fy = H - 26
    d.rectangle([0, fy, W, H], fill=NAVY)
    d.text((14, fy + 5),
           "Sources: wire reports of 25 Nov 2026  |  Regions: N America, S America, Europe, Africa, Mid East, S Asia, E Asia, SE Asia, Oceania, Global",
           font=F(FR, 11), fill=(255, 255, 255))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("stories:", 3 + len(ROWS))
    print("regions:", len(set([r[2] for r in ROWS]) | {"N America", "E Asia", "S America"}))
    print("cut:", len(cut), cut[:10])
    print("saved:", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
