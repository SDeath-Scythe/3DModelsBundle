#!/usr/bin/env python3
"""Writes the model list in README.md from each model's NOTES.md.

Run from the repo root after adding a model: python3 _shared/tools/make_list.py
Put a new item's name in GROUPS first. A model without notes or a viewer is left out. The name
in the list is the heading of NOTES.md, and the description is the line under it. The part from "## Not done yet" on is
written by hand, and this script keeps it as it is.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
KEEP = "## Not done yet"

GROUPS = [
    ("People", "person-receptionist person-waiter person-guest-dishdasha person-guest-abaya person-guest-arriving person-guest-phone person-guest-coffee person-child suitcase"),
    ("Wheelchair access", "ramp-run ramp-run-high ramp-landing ramp-rail ramp-rail-corner sign-access wheelchair sliding-door basin-wide mirror-tilt grab-rail grab-rail-fold shower-floor shower-seat shower-curtain help-cord"),
    ("Prayer room", "prayer-carpet mihrab-panel qibla-sign prayer-clock shoe-rack wash-station wash-stool book-stand sign-prayer"),
    ("Beds and bedroom furniture", "double-bed single-bed headboard-double headboard-twin bedside-table wardrobe desk "
     "round-table tub-armchair coat-stand"),
    ("Bedroom fittings and decoration", "curtains rug wall-hanging-red wall-hanging-brown oval-mirror reading-lamp telephone tv split-ac light-switch key-card-switch"),
    ("Small room items", "minibar room-safe kettle-tray towel-stack luggage-rack slippers toiletries bedroom-bin door-hanger"),
    ("Bathroom", "basin toilet mirror-shelf shower-screen shower-panel shower-tray shower-set towel-ring bath-towel-rail hairdryer wall-hook "
     "bathrobe toilet-roll-holder toilet-brush bath-mat pedal-bin"),
    ("Reception, lounge and corridor", "reception-desk lounge-chair side-table sofa coffee-table luggage-cart planter "
     "wall-clock floor-bin check-in-terminal key-card-tray card-encoder desk-bell card-reader leaflet-stand reception-sign"),
    ("Restaurant, bar and kitchen", "dining-table dining-chair buffet-counter plate-setting cup-and-saucer "
     "water-goblet cruet-set bud-vase drinks-station coffee-machine juice-dispenser bar-counter bar-stool tea-trolley "
     "kitchen-units food-lift"),
    ("Food on the tables and the buffet", "breakfast-plate pastry-stand bread-basket fruit-bowl cheese-board salad-bowls hot-dishes cereal-dispenser cold-buffet-table"),
    ("Restaurant kitchen", "gas-range extractor-hood steel-table pot-sink steel-fridge pass-dishwasher serving-pass wire-shelf stock-pot frying-pan utensil-rail chopping-board"),
    ("Meeting room", "meeting-table office-chair flip-chart"),
    ("Gym", "treadmill exercise-bike cross-trainer weight-bench dumbbell-rack exercise-ball"),
    ("Billiard room", "pool-table cue-rack billiard-lamp leather-sofa leather-armchair"),
    ("Event hall", "stage stage-steps head-table banquet-table banquet-chair lectern projector-screen "
     "covered-chair water-bottle notepad water-cooler paper-cups"),
    ("Hammam and spa", "hammam-slab hammam-basin hammam-bowl hammam-bench hammam-dome steam-room-front steam-bench steam-outlet sign-spa sauna-cabin sauna-bench "
     "sauna-heater sauna-bucket sauna-timer sauna-shower-bucket massage-table massage-stool spa-trolley spa-tray warm-lounger spa-counter"),
    ("Bar drinks and tools", "whisky-bottle gin-bottle rum-bottle wine-bottle sparkling-bottle tumbler-glass cocktail-glass beer-glass back-bar beer-tap "
     "cocktail-shaker ice-bucket glass-rack bar-tools bottle-fridge garnish-tray bar-till drink-menu"),
    ("Wedding", "couple-seat flower-arch wedding-cake dance-floor dance-floor-edge dj-desk party-speaker "
     "flower-stand table-flowers stage-drape stage-light welcome-board"),
    ("Kids' playroom", "play-house ball-pit play-table play-chair building-blocks toy-shelf teddy-bear foam-mat "
     "play-tunnel rocking-horse chalk-easel bean-bag activity-board sign-playroom"),
    ("Library", "bookcase bookcase-filler library-ladder globe newspaper-rack book-stack open-book"),
    ("Laundry and housekeeping", "staff-lockers washing-machine tumble-dryer ironing-board laundry-shelf laundry-cart housekeeping-cart"),
    ("Moroccan courtyard", "horseshoe-arch arch-column corner-pier plaster-frieze zellige-dado zellige-floor terracotta-floor courtyard-wall courtyard-wall-door studded-door lattice-screen beam-ceiling tiled-eave tiled-eave-corner courtyard-fountain"),
    ("Inside doors and windows", "room-door bathroom-door swing-door hall-door window window-blind roller-blind entrance-glass"),
    ("Lifts, stairs and safety", "lift-doors lift-cabin lift-buttons lift-directory fire-door staircase stairs-upper stairs-ground fire-extinguisher exit-sign exit-sign-door smoke-detector ceiling-sprinkler"),
    ("Pictures and wall art", "canvas-art wall-art-panel art-dunes art-arches art-fan-palm art-date-palm art-banana-leaf art-sea art-old-town art-star-panel art-brass-discs art-woven"),
    ("Signs and numbers", "room-number-plate floor-number-plate sign-digits sign-men sign-women sign-staff sign-gym sign-billiards sign-meeting sign-events sign-library sign-courtyard"),
    ("Public toilets", "toilet-cubicle urinal urinal-screen hand-dryer"),
    ("Car park", "shuttle-van street-lamp barrier-gate parking-sign wheel-stop"),
    ("Street and town outside", "road-straight road-crossing kerb pavement driveway-ramp drain-grate street-bollard litter-bin crossing-sign "
     "taxi-sign bus-shelter hotel-totem flagpole shop-row flats-block office-block arched-house hill-range "
        "city-bus box-truck road-junction pavement-corner parking-bays car-park-lane yard-slab flat-house flat-house-b house-terrace corner-flats mosque water-tank"),
    ("Inside walls", "wall-plain wall-door wall-door-double wall-door-narrow wall-window wall-tiled wall-tiled-door wall-tiled-door-wide wall-wood wall-marble "
     "wall-end mirror-wall skirting cornice"),
    ("Floors and ceilings", "floor-room floor-corridor floor-lobby floor-wood ceiling-room ceiling-corridor ceiling-tray "
     "ceiling-light ceiling-grid ceiling-grid-led cassette-ac air-diffuser"),
    ("Outside walls and windows", "facade-plain facade-one-window facade-three-windows facade-two-windows "
     "facade-window facade-slits facade-slits-round facade-strip facade-louvre facade-pilaster glass-curtain-wall "
     "facade-ledge facade-canopy facade-sign-band facade-crown facade-corner facade-band facade-band-corner facade-cornice "
     "facade-cornice-corner facade-cornice-end facade-ledge-corner facade-fin facade-lattice facade-plain-narrow facade-plain-shifted"),
    ("Entrance and ground floor", "sliding-entrance shopfront-glass service-entrance service-steps granite-column granite-beam granite-wall "
     "granite-platform entrance-steps arcade-soffit terrace-railing stone-ball-plinth wall-lantern pavers"),
    ("Roof", "flat-roof roof-parapet roof-box roof-floodlight"),
    ("Power, roof machines and cameras", "generator fuel-tank solar-panel satellite-dish antenna-mast rooftop-cooler dome-camera bullet-camera camera-screen"),
    ("Front office", "office-desk filing-cabinet office-printer key-cabinet shift-board"),
]
sys.path.insert(0, str(ROOT / "restaurant"))
import pieces  # noqa: E402  the restaurant's list: key, name and description of each piece
RESTAURANT = [(f"Restaurant: {t[0].lower() + t[1:]}", pieces.rows(r)) for t, r in pieces.SETS]
GROUPS += [(t, " ".join(k for k, *_ in r if (ROOT / "items" / k / "NOTES.md").exists())) for t, r in RESTAURANT]
ROOMS = "hotel-building street ground-floor middle-floor bedroom-floor roof-floor lift-lobby guest-room guest-room-blue guest-room-terracotta twin-room accessible-room apartment corridor reception restaurant meeting-room gym billiard-room event-hall wedding-hall hammam spa playroom library laundry-room courtyard prayer-room lounge-building lounge-street lounge-ground lounge-upper lounge-roof".split()


def named(folder):
    """a model's name and description: the heading of its NOTES.md and the line under it"""
    lines = [l.strip() for l in (folder / "NOTES.md").read_text().splitlines() if l.strip()]
    return lines[0].lstrip("# "), lines[1]


def check(folders):
    """every name is used once, is the same in the viewer, and has a real description"""
    seen, wrong = {}, []
    for folder in folders:
        name, about = named(folder)
        if name.lower() in seen:
            wrong.append(f"{folder.name} and {seen[name.lower()]} are both called {name}")
        seen[name.lower()] = folder.name
        if json.loads((folder / "item.json").read_text())["title"] != name:
            wrong.append(f"{folder.name}: the title in item.json isn't {name}")
        if len(about) < 40 or not about.endswith("."):
            wrong.append(f"{folder.name}: the description is too short or isn't a full sentence")
    if wrong:
        sys.exit("\n".join(wrong))


def row(folder):
    key = folder.name
    text = (folder / "NOTES.md").read_text()
    name, about = named(folder)
    about = about.replace(", put together only from the pieces in `items/`", "")
    size = re.search(r"^- \*\*Size[^:]*:\*\* (.+)$", text, re.M).group(1)
    size = re.split(r"\. (?=[A-Z])", size)[0].rstrip(".")
    pic = sorted((folder / "renders").glob("01_*.jpg"))[0].relative_to(ROOT)
    base = folder.relative_to(ROOT).as_posix()
    for ext in ("glb", "html"):
        if not (folder / f"{key}.{ext}").exists():
            sys.exit(f"{key} has no {ext} file")
    size = size[0].upper() + size[1:]
    return (f'| <a href="{base}"><img src="{pic.as_posix()}" width="170" alt="{name}"></a> | **[{name}]({base})**<br>'
            f"{about}<br>{size}.<br>Folder `{key}`: [Viewer]({base}/{key}.html) or [GLB file]({base}/{key}.glb) |")


def ready(kind):
    """the finished models: the ones with notes and a viewer"""
    return {p.name for p in (ROOT / kind).iterdir() if (p / "NOTES.md").exists() and (p / f"{p.name}.html").exists()}


def table(folders):
    return ["| Picture | Model |", "|---|---|", *map(row, folders), ""]


def anchor(title):
    return re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")


def main():
    listed = [k for _, keys in GROUPS for k in keys.split()]
    for name, want in (("items", listed), ("rooms", ROOMS)):
        if len(want) != len(set(want)) or ready(name) - set(want):
            sys.exit(f"{name}: not in the list {sorted(ready(name) - set(want))}, or a name is there twice")
        if set(want) - ready(name):
            print(f"{name} left out, not finished yet:", *sorted(set(want) - ready(name)))
    listed = [k for k in listed if k in ready("items")]
    rooms_done = [k for k in ROOMS if k in ready("rooms")]
    check([ROOT / "items" / k for k in listed] + [ROOT / "rooms" / k for k in rooms_done])
    groups = [(t, [k for k in keys.split() if k in listed]) for t, keys in GROUPS]
    groups = [(t, keys) for t, keys in groups if keys]
    readme = ROOT / "README.md"
    old = readme.read_text() if readme.exists() else ""
    keep = old[old.index(KEEP):] if KEEP in old else KEEP + "\n"

    rooms = "Rooms and building"
    out = ["# 3D models bundle", "",
           f"A hotel and a restaurant in 3D, made of **{len(listed)} separate pieces**. The pieces are put together into "
           f"**{sum(not k.startswith('lounge-') for k in rooms_done) - 2} hotel rooms and floors, a hotel building, a two-floor restaurant with a roof terrace, and a town around each of them**. You can use the pieces again for other places.", "",
           "- **To see a model turn in 3D:** open its viewer link, press GitHub's download button, and open the file in "
           "your browser.",
           *(["- **To walk through the whole hotel:** see [the walkthrough](walkthrough)."] if (ROOT / "walkthrough/README.md").exists() else []),
           *(["- **To walk through the whole restaurant:** see [its walkthrough](restaurant/walkthrough), and [its blueprint and pieces](restaurant)."] if (ROOT / "restaurant/walkthrough/README.md").exists() else []),
           *(["- **To hear the sounds of the hotel:** see [the sounds](sounds)."] if (ROOT / "sounds/README.md").exists() else []),
           "- **To use a model on a website:** take its GLB file.",
           "- **To make a new one:** follow [How we make the models](HOW-WE-MAKE-MODELS.md).", "",
           "## Contents", "",
           f"- [{rooms}](#{anchor(rooms)}) ({len(rooms_done)})"]
    out += [f"- [{t}](#{anchor(t)}) ({len(k)})" for t, k in groups]
    out += [f"- [Not done yet](#{anchor(KEEP[3:])})", "", f"## {rooms}", ""]
    out += table([ROOT / "rooms" / k for k in rooms_done])
    for title, keys in groups:
        out += [f"## {title}", "", *table([ROOT / "items" / k for k in keys])]
    readme.write_text("\n".join(out) + "\n" + keep)
    print(f"README.md: {len(listed)} pieces, {len(rooms_done)} rooms and buildings")


if __name__ == "__main__":
    main()
