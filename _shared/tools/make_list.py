#!/usr/bin/env python3
"""Writes the model list in README.md from each model's NOTES.md.

Run from the repo root after adding a model: python3 _shared/tools/make_list.py
Put a new item's name in GROUPS first. The part from "## Not done yet" on is
written by hand, and this script keeps it as it is.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
KEEP = "## Not done yet"

GROUPS = [
    ("Beds and bedroom furniture", "double-bed single-bed headboard-double headboard-twin bedside-table wardrobe desk "
     "round-table tub-armchair coat-stand"),
    ("Bedroom fittings and decoration", "curtains rug canvas-art reading-lamp telephone tv split-ac"),
    ("Bathroom", "basin toilet mirror-shelf shower-screen shower-panel shower-tray shower-set towel-ring"),
    ("Reception, lounge and corridor", "reception-desk lounge-chair side-table sofa coffee-table luggage-cart planter "
     "wall-clock wall-art-panel floor-bin"),
    ("Restaurant, bar and kitchen", "dining-table dining-chair buffet-counter bar-counter bar-stool tea-trolley "
     "kitchen-units"),
    ("Meeting room", "meeting-table office-chair"),
    ("Inside doors and windows", "room-door bathroom-door window entrance-glass"),
    ("Inside walls", "wall-plain wall-door wall-door-narrow wall-window wall-tiled wall-tiled-door wall-wood wall-marble "
     "wall-end skirting cornice"),
    ("Floors and ceilings", "floor-room floor-corridor floor-lobby ceiling-room ceiling-corridor ceiling-tray "
     "ceiling-light air-diffuser"),
    ("Outside walls and windows", "facade-plain facade-one-window facade-three-windows facade-two-windows "
     "facade-window facade-slits facade-slits-round facade-strip facade-louvre facade-pilaster glass-curtain-wall "
     "facade-ledge facade-canopy facade-sign-band facade-crown"),
    ("Entrance and ground floor", "sliding-entrance shopfront-glass granite-column granite-beam granite-wall "
     "granite-platform entrance-steps arcade-soffit terrace-railing stone-ball-plinth wall-lantern pavers"),
    ("Roof", "flat-roof roof-parapet roof-box roof-floodlight"),
]
NAMES = {"tv": "TV", "split-ac": "Split AC", "headboard-double": "Double headboard", "headboard-twin": "Twin headboard"}
ROOMS = "hotel-building guest-room twin-room apartment corridor reception restaurant meeting-room".split()


def row(folder):
    key = folder.name
    text = (folder / "NOTES.md").read_text()
    body = [l.strip() for l in text.splitlines() if l.strip() and not l.startswith("#")]
    about = body[0].replace(", put together only from the pieces in `items/`", "")
    size = re.search(r"^- \*\*Size[^:]*:\*\* (.+)$", text, re.M).group(1)
    size = re.split(r"\. (?=[A-Z])", size)[0].rstrip(".")
    pic = sorted((folder / "renders").glob("01_*.jpg"))[0].relative_to(ROOT)
    base = folder.relative_to(ROOT).as_posix()
    for ext in ("glb", "html"):
        if not (folder / f"{key}.{ext}").exists():
            sys.exit(f"{key} has no {ext} file")
    name = NAMES.get(key, key.replace("-", " ").capitalize())
    size = size[0].upper() + size[1:]
    return (f'| <a href="{base}"><img src="{pic.as_posix()}" width="150" alt="{name}"></a> | **[{name}]({base})** | '
            f"{about} | {size} | [GLB]({base}/{key}.glb), [viewer]({base}/{key}.html) |")


def table(folders):
    return ["| | Model | What it is | Size | Files |", "|---|---|---|---|---|", *map(row, folders), ""]


def anchor(title):
    return re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")


def main():
    listed = [k for _, keys in GROUPS for k in keys.split()]
    for name, want in (("items", listed), ("rooms", ROOMS)):
        have = {p.name for p in (ROOT / name).iterdir() if (p / "NOTES.md").exists()}
        if len(want) != len(set(want)) or have != set(want):
            sys.exit(f"{name}: not in the list {sorted(have - set(want))}, no such model {sorted(set(want) - have)}, "
                     f"or a name is there twice")
    readme = ROOT / "README.md"
    old = readme.read_text() if readme.exists() else ""
    keep = old[old.index(KEEP):] if KEEP in old else KEEP + "\n"

    rooms = "Rooms and building"
    out = ["# 3D models bundle", "",
           f"A hotel in 3D, made of **{len(listed)} separate pieces**. The pieces are put together into "
           f"**{len(ROOMS) - 1} rooms and one building**, and you can use them again for other places.", "",
           "- **To see a model turn in 3D:** open its viewer link, press GitHub's download button, and open the file in "
           "your browser.",
           "- **To use a model on a website:** take its GLB file.",
           "- **To make a new one:** follow [How we make the models](HOW-WE-MAKE-MODELS.md).", "",
           "## Contents", "",
           f"- [{rooms}](#{anchor(rooms)}) ({len(ROOMS)})"]
    out += [f"- [{t}](#{anchor(t)}) ({len(k.split())})" for t, k in GROUPS]
    out += [f"- [Not done yet](#{anchor(KEEP[3:])})", "", f"## {rooms}", ""]
    out += table([ROOT / "rooms" / k for k in ROOMS])
    for title, keys in GROUPS:
        out += [f"## {title}", "", *table([ROOT / "items" / k for k in keys.split()])]
    readme.write_text("\n".join(out) + "\n" + keep)
    print(f"README.md: {len(listed)} pieces, {len(ROOMS)} rooms and buildings")


if __name__ == "__main__":
    main()
