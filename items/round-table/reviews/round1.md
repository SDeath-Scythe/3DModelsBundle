# Review round 1: round-table

Looked at: picture 01 (no close-up yet); `scripts/build.py`; `round-table.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (11 parts, 4,960 triangles, 0.41 MB). The open edges it lists are the edge band and the column collar; both face outwards and are closed off by the part behind them.

## Problems

None found.

## Checked and fine

- 0.70 across, 0.72 high, base 0.42 across. Good size for a hotel room, and steady.
- Top, edge band, plate, column, collar, base and pad meet within 0.5 mm. The dark edge band is 2 mm thick and does not flicker against the walnut.
- Stands on z = 0, centred.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: PASS
