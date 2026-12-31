"""Pictures for the street: asphalt, worn road paint, paving bricks and hill rock. Our own pictures, colour and relief.
Run: python3 _shared/tools/make_street.py"""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_stone.py")).read()
exec(src[:src.index('stone("stone_cream"')].replace("__file__", repr(os.path.abspath(__file__))))      # noise, blocks and saving

# asphalt, 4 x 4 m: small stones, a few darker patches and lighter wheel tracks (they run along x)
n = 1024; g, s, b = tile_noise(n, 420, 420, 901), tile_noise(n, 300, 300, 902), fbm(n, 5, 5, 903, 5)
y = np.arange(n) / n; track = sum(np.exp(-((y - c) / .07) ** 2) for c in (.21, .66))[:, None]
c = ramp(.44 + (b - .5) * .34 + track * .10 + (g - .5) * .26, [(0, (56, 57, 60)), (.5, (84, 84, 86)), (1, (120, 118, 115))])
c = c + (np.clip((s - .80) / .2, 0, 1) * 46)[..., None]; save(c, "asphalt.jpg", 84); save(normal(g * 1.5 + s * 1.2, .8), "asphalt_n.jpg", 78)
# road paint, 2 x 2 m: white, worn through to the asphalt in small specks
m = 768; w = np.clip((fbm(m, 60, 60, 911, 4) * .7 + fbm(m, 6, 6, 915, 4) * .5 - .80) / .07, 0, 1)
save(ramp(fbm(m, 9, 9, 921, 4), [(0, (208, 206, 199)), (1, (236, 234, 228))]) * (1 - w[..., None]) + 96 * w[..., None], "road_paint.jpg", 84)
# paving bricks, 1.6 x 1.6 m: 20 x 10 cm, warm grey with some sand and red ones
rows = [(.1 * i, .1 * (i + 1), [(.1 if i % 2 else 0) + .2 * k for k in range(8)]) for i in range(16)]
stone("paving_brick", rows, [(0, (138, 112, 98)), (.18, (160, 142, 126)), (.5, (178, 168, 154)), (.8, (196, 184, 164)), (1, (206, 190, 164))], 931, .006, (112, 102, 90), .008, .9, spread=.9)
# hill rock, repeats every 30 m: brown rock, bent and broken so no grid shows, darker in the folds
Y, X = np.mgrid[0:n, 0:n]; wx, wy = (fbm(n, 5, 5, 951, 5) - .5) * 300, (fbm(n, 5, 5, 957, 5) - .5) * 300
bent = lambda f: f[(Y + wy).astype(int) % n, (X + wx).astype(int) % n]; ridge = lambda f: 1 - np.abs(f - .5) * 2
r, q, d, l = bent(fbm(n, 6, 4, 941, 7)), ridge(bent(fbm(n, 9, 6, 961, 6))), fbm(n, 70, 70, 945, 3), bent(fbm(n, 3, 13, 948, 5))
c = ramp(r * .55 + d * .20 + l * .35 - .05, [(.15, (104, 82, 65)), (.42, (146, 119, 95)), (.62, (172, 146, 119)), (.9, (206, 185, 158))])
save(c * (1 - .20 * np.clip((q - .55) / .45, 0, 1)[..., None] ** 2), "rock_hill.jpg", 84)
