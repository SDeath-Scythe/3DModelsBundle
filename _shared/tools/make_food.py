"""Three small pictures for the food: a mottled skin, a baked crust and rice. Run: python3 make_food.py"""
import numpy as np, os
from PIL import Image, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures"); r = np.random.default_rng(5); N = 256
def cloud(f):
    k = np.fft.fftfreq(N)[:, None] ** 2 + np.fft.fftfreq(N)[None] ** 2; s = np.fft.fft2(r.normal(size=(N, N))) * np.exp(-k * (N / f) ** 2 * 6); x = np.real(np.fft.ifft2(s)); return (x - x.min()) / (x.max() - x.min())
def save(n, a): Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).save(os.path.join(OUT, n), quality=86)
m = .80 + .20 * cloud(5) - .10 * (cloud(40) > .62); save("food_skin.jpg", np.stack([m, m * .985, m * .96], -1))
c = np.clip(cloud(4) * 1.5 - .3, 0, 1)[..., None]; f = .92 + .16 * (cloud(60)[..., None] - .5)
save("food_crust.jpg", (np.array([.85, .64, .39]) * (1 - .62 * c) + np.array([.60, .36, .17]) * .62 * c) * f)
im = np.full((N, N, 3), .80) * np.array([1, .97, .88]); im = Image.fromarray(np.uint8(im * 255))
from PIL import ImageDraw
d = ImageDraw.Draw(im)
for _ in range(2600):
    x, y = r.integers(0, N, 2); t = r.uniform(0, 3.14); L = r.uniform(4, 7); v = int(r.uniform(225, 255)); q = (v, int(v * .985), int(v * r.choice([.93, .93, .93, .62])))
    for ox in (-N, 0, N):
        for oy in (-N, 0, N): d.line((x + ox - L * np.cos(t), y + oy - L * np.sin(t), x + ox + L * np.cos(t), y + oy + L * np.sin(t)), fill=q, width=3)
im.filter(ImageFilter.GaussianBlur(.5)).save(os.path.join(OUT, "food_rice.jpg"), quality=86)
