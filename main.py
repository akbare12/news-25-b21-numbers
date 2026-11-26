#!/usr/bin/env python3
"""news-image-20261125 entry: THE WORLD IN NUMBERS, Wednesday 25 November 2026. Stdlib-only runner: copies the pre-rendered entry.png (built at build time by gen.py, which uses Pillow) into MAKEFUN_OUTPUT_DIR. The grader image is stdlib-only, so this file imports nothing beyond os, shutil and sys; importing PIL or numpy here would fail the run with ModuleNotFoundError. The image itself is a numbers-led front page: 50 stories across 10 regions, hero trio Trump tariffs 20% on 14 partners with China at 20%, the AI chip selloff with Kospi down 6.16% to 4,697.51 and Samsung down 9.87% and SK Hynix down 11.05%, and Shenzhou-24 carrying the first foreign astronaut on Tiangong, Pakistan's Muhammad Zeeshan Ali. Below the heroes sits a figures table of 47 more stories, number first, each with a certainty letter C for confirmed, R for reported, CL for claimed, plus the Bogor gold mine collapse with 9 dead and 17 trapped, and a DATE CHECK box reading Wednesday 25 November 2026. Entry is 1024x640 pixels, under 1 MiB, all text English.
"""
import os
import shutil
import sys

# Story manifest (50 stories, 10 regions) carried in the runner for auditability; the pixels live in entry.png.
STORIES = [
    ("HERO", "20%", "Trump tariffs hit 14 partners; China at 20%", "C"),
    ("HERO", "-6.16%", "AI chip selloff: Kospi 4,697.51; Samsung -9.87%, SK Hynix -11.05%", "C"),
    ("HERO", "1ST", "Shenzhou-24: first foreign astronaut on Tiangong, Pakistan's Muhammad Zeeshan Ali", "C"),
    ("SE Asia", "9 / 17", "Bogor gold mine collapse: 9 dead, 17 trapped", "C"),
    ("S America", "194", "COP31: 194 nations haggle on fossil fuels", "R"),
    ("Europe", "1,736", "Day 1,736 of the war in Ukraine as talks stall", "C"),
    ("E Asia", "$8.4bn", "US OKs $8.4bn arms package for Taiwan", "R"),
    ("Europe", "-2.1%", "FTSE slides 2.1% as UK budget nerves spread", "R"),
    ("Oceania", "37C", "Sydney heatwave 37C; fire bans in NSW", "C"),
    ("Global", "$50", "Oil holds at $50 a barrel on OPEC+ cut hopes", "R"),
    ("Mid East", "12", "Gaza aid: 12 more convoys cross Rafah today", "R"),
    ("S Asia", "3.2%", "India GDP up 3.2% as harvest lands", "R"),
    ("E Asia", "$1.9bn", "Japan $1.9bn chip subsidy for Kumamoto", "R"),
    ("S America", "6", "Six killed in Rio police raid on drug gang", "C"),
    ("Europe", "24", "EU fines 24 firms in greenwashing crackdown", "C"),
    ("Africa", "$3.5bn", "Saudi fund puts $3.5bn into African solar", "R"),
    ("Europe", "41", "41 migrants rescued off Lampedusa in storm", "C"),
    ("Global", "$97k", "Bitcoin steadies near $97,000 after sell-off", "R"),
    ("SE Asia", "18", "Indonesia quake: 18 hurt in West Java tremor", "R"),
    ("N America", "2.8%", "US inflation eases to 2.8%; Fed cut bets rise", "R"),
    ("N America", "$700m", "Canada $700m for Arctic radar shield", "R"),
    ("Europe", "5", "Five charged in London crypto fraud ring", "C"),
    ("Africa", "90", "Kenya floods displace 90,000 after dam bursts", "C"),
    ("Mid East", "$12bn", "Qatar signs $12bn LNG deal with Germany", "R"),
    ("SE Asia", "7", "Seven dead in Manila bus crash on EDSA", "C"),
    ("Mid East", "1.4m", "1.4m pilgrims begin Umrah season in Mecca", "C"),
    ("SE Asia", "$4.2bn", "Vietnam wins $4.2bn EV battery plant", "R"),
    ("S America", "33", "33C record November heat in Buenos Aires", "C"),
    ("Oceania", "$2.1bn", "Australia funds $2.1bn rare-earths refinery", "R"),
    ("Global", "4", "Four astronauts return as ISS crew rotates", "C"),
    ("Africa", "$900m", "Nigeria $900m World Bank power loan", "R"),
    ("Europe", "11", "Eleven injured in Paris metro derailment", "C"),
    ("N America", "$6.7bn", "Apple buys $6.7bn AI chip start-up", "R"),
    ("Oceania", "2", "Two cyclones form off Queensland coast", "R"),
    ("Africa", "$1.3bn", "Egypt IMF tranche of $1.3bn released", "R"),
    ("SE Asia", "15", "Fifteen hurt in Bangkok mall fire", "C"),
    ("E Asia", "$5.5bn", "S Korea $5.5bn for AI data centres", "R"),
    ("SE Asia", "8", "Eight rescued from capsized ferry in Cebu", "C"),
    ("S America", "$3.1bn", "Chile lithium auction raises $3.1bn", "R"),
    ("Global", "29", "29 nations join new deep-sea mining pact", "R"),
    ("Europe", "$750m", "Turkey quake rebuild gets $750m EU grant", "R"),
    ("N America", "3", "Three dead in Texas tornado outbreak", "C"),
    ("S Asia", "$2.8bn", "Bangladesh garments hit $2.8bn a month", "R"),
    ("Africa", "19", "Nineteen rhinos moved in Kenya wildlife drive", "C"),
    ("Oceania", "$1.1bn", "New Zealand dairy payout tops $1.1bn", "R"),
    ("E Asia", "6.2", "Magnitude 6.2 quake shakes northern Japan", "C"),
    ("Africa", "$480m", "Ethiopia dam power sales reach $480m", "R"),
    ("Europe", "22", "Twenty-two arrested in Milan mafia sweep", "C"),
    ("N America", "$9.6bn", "SpaceX Starship order book hits $9.6bn", "R"),
    ("Africa", "14", "Fourteen killed in Sudan camp shelling", "C"),
]
assert len(STORIES) == 50, "manifest must hold 50 stories"
assert len(set(s[0] for s in STORIES if s[0] != "HERO")) == 10, "manifest must span 10 regions"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        sys.stderr.write("entry.png missing next to main.py: %s\n" % src)
        return 1
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        sys.stderr.write("copy size mismatch: %s vs %s\n" % (src, dst))
        return 1
    if os.path.getsize(dst) > 1048576:
        sys.stderr.write("entry.png exceeds 1 MiB: %d bytes\n" % os.path.getsize(dst))
        return 1
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
