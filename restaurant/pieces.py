"""The list of every separate piece of the restaurant. `python3 restaurant/pieces.py` writes README.md, which shows what is done."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

SETS = [
 ('Front of the building', """
front-frame|White frame section|plastered surround that runs along the top of the upper floor, with a line of light inside it
front-frame-side|White frame side|the same surround going up the side of the glass front
front-frame-corner|White frame corner|where the top and the side of the surround meet
front-glass|Frameless glass pane|floor-to-ceiling blue-tinted pane with a thin black joint
front-canopy|Slatted street canopy|red-brown slats in a deep steel frame, hung from the wall over the terrace
front-letters|Building letters|raised letters that read RESTAURANT
diamond-panel|Diamond relief panel|white wall panel with a raised diamond lattice
shop-window-dark|Dark-framed shop window|wide fixed window for the ground floor
folding-glass|Folding glass wall|glass leaves that fold aside to open the lounge to the terrace
entrance-pull-doors|Glass entrance doors|two tall glass leaves with long steel pull bars
terrace-step|Stone terrace step|one light-grey step, 15 cm high
terrace-tiles|Large terrace tiles|floor section of big light-grey tiles
grass-trough|Long grass planter|low stone planter with tall grasses and white pebbles
ground-uplight|Ground uplight|small round light set in the paving
soffit-panel|Terrace ceiling panel|white ceiling section with small downlights
outside-wall|White outside wall|plastered wall section divided into large fields by fine shadow lines
outside-corner|White outside corner|corner piece for the outside wall
rain-pipe|Red wall pipe|red water pipe that runs up the outside wall, with a valve
terrace-wall|Low terrace wall|pale stone wall that closes the side of the terrace
menu-lectern|Menu stand|lit stand by the entrance that holds the menu
cage-pendant|Wire cage lamp|open geometric lamp for under the canopy"""),
 ('Terrace furniture', """
rattan-lounge-chair|Rattan lounge chair|low woven chair without arms, with white cushions
rattan-sofa|Rattan two-seat sofa|low woven sofa with white cushions
slatted-table|Slatted square table|teak slats on a white centre foot
white-leg-table|White-legged square table|wood top on a thin white frame
cordless-lamp|Cordless table lamp|small white mushroom lamp
napkin-holder|Napkin holder|white holder with two curved sides and folded napkins
wall-speaker|Wall speaker|small outdoor speaker on a bracket"""),
 ('Tables', """
pedestal-table|Round white table|small round top on one wide foot
long-table|Long white table|rounded ends on ribbed legs, seats twelve
cloud-table|Cloud table|white dining table with a wavy outline on three thick legs
ribbed-drum-table|Ribbed drum table|round wood top on a fluted drum
three-post-table|Three-post table|round wood top on three thick posts
plank-table|Round plank table|outdoor table with a planked round top
wall-table|Wall-hung table|square top fixed to the wall, with one leg
oval-table|Long oval table|white oval table for the private room
acrylic-table|Floating oak table|thick oak top on clear panels"""),
 ('Chairs and seats', """
doughnut-chair|Doughnut chair|round woolly seat with a ring-shaped back
low-back-chair|Low-back walnut armchair|dark wood with a padded seat
curved-oak-chair|Curved oak armchair|bent wooden back with a padded seat
bubble-chair|Bubble armchair|chunky white woolly armchair
wishbone-chair|Wishbone chair|wood with a woven cord seat and a Y-shaped back
roll-back-chair|Padded ring-back chair|round seat with a thick padded roll for a back
rope-chair|Rope-back chair|white metal frame with a grey rope back
booth-sofa|Booth sofa|grey padded bench on a white base
niche-bench|Long wall bench|cream bench section with padded back rolls
niche-bench-end|Wall bench end|rounded end for the long bench
high-chair|High chair|wooden chair with a tray for a small child
round-stool|Round stool|small padded stool"""),
 ('Lounge walls, floor and lights', """
limewash-wall|Limewash wall|warm grey wall section, 3.9 m high
ribbed-wall|Ribbed wall|cream wall section with upright ribs
niche-wall|Arched niche wall|rough plaster wall with a lit arch set into it
arched-window-wall|Arched window wall|wall with a white-framed arched window
arched-door-wall|Arched door wall|wall with a white arched double glass door
porthole-wall|Porthole wall|partition with round openings
open-doorway-wall|Open doorway wall|wall section with a plain opening
plaster-column|Plaster column|square grey column
wall-grille|Long wall grille|slim air grille for high on the wall
arch-floor-mirror|Arched floor mirror|tall mirror that leans on the wall
concrete-floor|Polished concrete floor|floor section with fine cracks and a soft shine
round-duct|Round air duct|white duct section for an open ceiling
duct-outlet|Duct outlet|round air outlet under the duct
sheer-curtain|Sheer curtain|light cream curtain on a slim wall rail
marble-globe-lamp|Marble and globe lamp|glass globe under a marble cylinder
paper-lantern|Paper lantern|large round paper lamp
dome-lamp|White dome lamp|wide white metal shade
leaf-lamp|Leaf lamp|glowing fabric in the shape of one long leaf
monstera-pot|Large leafy pot plant|split-leaf plant in a pale pot
service-station|Waiter station|cabinet with shelves for plates, glasses and menus"""),
 ('Courtyard', """
garden-wall|White courtyard wall|high plastered outside wall with a cap
folding-roof|Folding fabric roof|pleated cream fabric that hangs between two tracks
lit-tree|Tree with fairy lights|tree in a round bed of pebbles
hanging-ivy|Hanging ivy|ivy strands that hang from a wire between two ceiling hooks
star-lamp|Hanging star|small lit star
stacked-fountain|Stacked-stone fountain|water running over layers of stone
round-stage|Curved stage|low white stage with a rounded front
arch-light|Lit arch|arch of light that stands on the stage, in three sizes
microphone-stand|Microphone stand|microphone on a round-foot stand
round-rug|Round rug|cream rope rug with a sand-colored ring"""),
 ('Counter', """
order-counter|Ribbed order counter|counter section with upright ribs and a stone top
order-counter-end|Order counter corner|corner piece for the counter
cake-case|Cake display case|lit glass case with shelves
qr-stand|QR menu stand|small table stand with a made-up code
syrup-bottles|Syrup bottles|row of bottles with pumps
cup-stack|Stacked cups|cups ready beside the coffee machine
open-shelf|Open wall shelf|wood shelf on hidden brackets
blender|Blender|jug blender for smoothies
citrus-press|Citrus press|hand press for orange juice
bill-tray|Bill tray|small tray with a bill folder"""),
 ('Tableware', """
speckled-cup|Speckled cup|stoneware cup without a handle
stoneware-jug|Stoneware jug|tall jug with a handle and a pinched spout
serving-board|Oak serving board|board with a stepped edge
speckled-plate|Speckled plate|stoneware plate with a dark rim
pasta-bowl|Wide-rim bowl|deep bowl for pasta
black-plate|Black plate|flat matt plate
chip-pail|Small metal pail|bucket for chips
gold-pan|Gold-handled pan|small pan for eggs
ribbed-glass|Ribbed glass|short drinking glass with upright ribs
glass-teapot|Glass teapot|clear teapot with tea and mint
napkin-cutlery|Rolled cutlery|knife and fork in a tied napkin
bulb-vase|Bulb vase|white round vase with flowers
dried-stems-vase|Dried-stem vase|tall vase with pampas stems"""),
 ('Food and drinks', """
french-toast|French toast|thick toast with berries and cream
turkish-eggs|Turkish eggs|poached eggs on yoghurt with chilli butter
chocolate-fondant|Chocolate fondant|small cake with ice cream
corn-ribs|Corn ribs|curled grilled corn with a dip
pasta-dish|Pasta|creamy pasta in a wide bowl
loaded-fries|Loaded fries|fries with sauce and herbs
eggs-benedict|Eggs Benedict|eggs on muffins with hollandaise
orange-juice|Orange juice|tall glass with a straw
latte|Latte|cup of coffee with a leaf drawn in the milk
iced-coffee|Iced coffee|tall glass with ice and milk"""),
 ('Rooftop', """
roof-deck|Deck boards|floor section of brown boards
white-parapet|White roof edge|low outside wall with a cap
slatted-screen|Slatted screen|orange-brown slats between black posts"""),
]
REUSED = [
 ('People', 'person-waiter person-guest-dishdasha person-guest-abaya person-guest-phone person-guest-coffee person-child'),
 ('Counter and tables', 'bar-till card-reader coffee-machine back-bar bottle-fridge drink-menu tumbler-glass juice-dispenser bud-vase'),
 ('Kitchen', 'gas-range extractor-hood steel-table pot-sink steel-fridge pass-dishwasher serving-pass wire-shelf stock-pot frying-pan utensil-rail chopping-board swing-door ceiling-grid-led wall-plain'),
 ('Toilets', 'toilet basin-wide mirror-tilt hand-dryer pedal-bin sign-men sign-women grab-rail toilet-brush toilet-roll-holder floor-bin bathroom-door wall-tiled wall-tiled-door wall-tiled-door-wide'),
 ('Stairs, safety and air', 'stairs-ground terrace-railing fire-door exit-sign-door fire-extinguisher smoke-detector bullet-camera dome-camera light-switch party-speaker ceiling-room'),
 ('Roof and outside', 'flat-roof rooftop-cooler water-tank fuel-tank solar-panel antenna-mast wall-lantern service-steps planter'),
 ('Street and town', 'road-straight road-crossing road-junction kerb drain-grate pavement pavement-corner pavers yard-slab parking-bays parking-sign crossing-sign street-lamp street-bollard litter-bin bus-shelter city-bus shuttle-van box-truck taxi-sign flat-house flat-house-b house-terrace arched-house corner-flats shop-row office-block flats-block mosque hill-range'),
]


PLACES = [('the building', 'lounge-building'), ('the ground floor', 'lounge-ground'), ('the upper floor', 'lounge-upper'), ('the roof terrace', 'lounge-roof'), ('the street and town', 'lounge-street')]


def done(key): return all((ROOT / 'items' / key / f).exists() for f in ('NOTES.md', f'{key}.glb', f'{key}.html'))


def rows(text): return [r.split('|') for r in text.strip().splitlines()]


if __name__ == '__main__':
    every = [r for _, t in SETS for r in rows(t)]; n = sum(done(k) for k, *_ in every)
    assert len({k for k, *_ in every}) == len(every)
    gone = [k for _, t in REUSED for k in t.split() if not (ROOT / 'items' / k).exists()]
    if gone: sys.exit(f'not in the repo: {gone}')
    out = ['# Restaurant', '', 'A two-floor restaurant with a terrace, a courtyard and a roof deck, made from separate pieces that are all in [items](../items).', '',
           f'**{n} of {len(every)} new pieces are done.** It also uses {sum(len(t.split()) for _, t in REUSED)} pieces that were already in this repo.', '',
           '- **To walk through it:** see [the walkthrough](walkthrough).',
           '- **The whole places, each as one model:** ' + ', '.join(f'[{t}](../rooms/{k})' for t, k in PLACES) + '.', '',
           '![Blueprint](blueprint/blueprint.jpg)', '', '## New pieces', '']
    for title, t in SETS:
        r = rows(t); out += [f'### {title} ({sum(done(k) for k, *_ in r)} of {len(r)})', '', '| Done | Piece | What it is |', '|---|---|---|']
        out += [f"| {'✅' if done(k) else '⬜'} | {f'[{name}](../items/{k})' if done(k) else name} | {about[0].upper() + about[1:]} |" for k, name, about in r] + ['']
    out += ['## Pieces it takes from the rest of the repo', '']
    out += [f'- **{title}:** ' + ', '.join(f'[{k}](../items/{k})' for k in t.split()) for title, t in REUSED] + ['']
    (ROOT / 'restaurant' / 'README.md').write_text('\n'.join(out)); print(n, 'of', len(every))
