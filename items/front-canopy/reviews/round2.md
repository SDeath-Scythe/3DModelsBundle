# Review round 2: front-canopy

Looked at: 01 to 07, all views.

## Earlier problems
- slats running the wrong way: fixed. They run from the wall to the street beam, two of them wider (01, 06).
- stepped corners: fixed. Four beams of one height meet in a clean cut corner (02, 05).

## Problems
1. (medium) The wood grain on the slats is too big and too strong. From below, which is how people on the terrace see it, the wavy dark bands make the straight slats look warped, like roof tiles (03, also 02). Change: in `scripts/build.py` give the slats the calmer `wood_cedar.jpg` in place of `wood_walnut.jpg`, and raise their `uv` from .9 to about 2; keep the red-brown tone. Render 02 and 03 again.
2. (low) The two cross bars do not touch the slats: there is a 15 mm gap above the thin slats and 5 mm above the wide ones, seen as a row of light specks under the bar (02). Change: bring all slat tops up to 0.1948 m: thin slats .1648 high with centre z .1124, wide slats .1698 high with centre z .1099.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The slats have a calm, straight grain that differs from slat to slat, and all their tops lie at one height under the cross bars. The soft dark patches seen from below are the shadows of the cross bars. Seen in the new final pictures.

Verdict: PASS
