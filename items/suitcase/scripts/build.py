"""A hard suitcase on four wheels with its handle up. 0.40 m wide, 0.25 m deep, 0.62 m high, 1.00 m with the handle."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from people import *
a = args(); root = start("suitcase")
shell, trim, steel, rubber, lin = mat("shell_sage", "#7f9a8c", .38, coat=.25), mat("trim_dark", "#2c3331", .5), mat("handle_steel", "#c9cccd", .25, 1), mat("wheel_rubber", "#1b1c1d", .7), mat("zip_dark", "#1f2423", .6)
def case(P):
    d = block(P, (0, 0, .335), (.200, .118, .285), .045); rib = .0042 * np.clip(1.6 * np.cos(P[:, 0] * 2 * math.pi / .050), -1, 1) * np.clip((.250 - np.abs(P[:, 2] - .335)) / .02, 0, 1) * (np.abs(P[:, 1]) > .060) * np.clip((.172 - np.abs(P[:, 0])) / .01, 0, 1); return d - rib
skin_of("shell_front", lambda P: np.maximum(case(P), P[:, 1] + .0035), (-.22, -.14, .03), (.22, .02, .64), .0042, root, shell, 5200, smooth=40); skin_of("shell_back", lambda P: np.maximum(case(P), -P[:, 1] + .0035), (-.22, -.02, .03), (.22, .14, .64), .0042, root, shell, 5200, smooth=40)
bm = bmesh.new(); pts = [(x, 0, z + .335) for x, z in rounded_rect(.394, .564, .043, 6)]; bm_tube(bm, pts, .0040, 8, closed=True); from_bm("zip", bm, root, lin, smooth=60)
for i, (x, y) in enumerate(((-.150, -.085), (.150, -.085), (-.150, .085), (.150, .085)), 1):
    bm = bmesh.new(); bm_cyl(bm, .020, .040, .060, 24, (x, y, 0), .003); bm_box(bm, (.034, .012, .030), (x, y - .019, .036), .004); bm_box(bm, (.034, .012, .030), (x, y + .019, .036), .004); from_bm(f"fork_{i}", bm, root, trim, smooth=40); bm = bmesh.new()
    for s in (-1, 1): bm_cyl(bm, .0225, s * .008 - .0045, s * .008 + .0045, 24, (x, .0225, y) if False else (x, y, .0225), .002, axis="y")
    from_bm(f"wheel_{i}", bm, root, rubber, smooth=40)
for s, n in ((-1, "left"), (1, "right")): rod(f"handle_bar_{n}", .0075, .400, (s * .070, .088, .800), root, steel, 16)
bm = bmesh.new(); bm_tube(bm, smooth_path([(-.072, .088, .965), (-.070, .088, .988), (-.050, .088, .994), (0, .088, .995), (.050, .088, .994), (.070, .088, .988), (.072, .088, .965)], 5), .0125, 12); from_bm("handle_grip", bm, root, trim, smooth=60)
box("handle_plate", (.190, .040, .010), (0, .088, .618), root, trim, .004); bm = bmesh.new(); bm_tube(bm, smooth_path([(-.075, -.030, .612), (-.060, -.030, .636), (0, -.030, .641), (.060, -.030, .636), (.075, -.030, .612)], 6), .0080, 10); from_bm("top_handle", bm, root, trim, smooth=60)
bm = bmesh.new(); bm_tube(bm, smooth_path([(.192, 0, .250), (.216, 0, .270), (.221, 0, .335), (.216, 0, .400), (.192, 0, .420)], 6), .0080, 10); from_bm("side_handle", bm, root, trim, smooth=60); box("lock", (.012, .030, .070), (-.199, 0, .470), root, trim, .003); box("lock_dials", (.004, .020, .036), (-.2055, 0, .478), root, steel, .001)
finish(a, {"02_top": dict(direction=(-.6, -1, .8), box=((-.2, -.13, .52), (.2, .13, 1.01)), lens=70)}, hero=(-.55, -1, .30))
