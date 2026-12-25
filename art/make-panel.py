# Draws Source/assets/panel.jpg: a night sky of the 1930s, with the wheel as an orrery. Everything is made here, no picture is needed.
#   python3 art/make-panel.py
# The lettering is Monoton and Old Standard (SIL Open Font License, texts in Source/assets).
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, '..', 'Source', 'assets')
W, H, S = 2160, 1600, 2                     # twice the window, drawn at twice that again
NIGHT, IVORY, YELLOW, RUST = (np.array(c, 'float32') for c in ((31, 45, 64), (226, 220, 199), (240, 184, 72), (178, 84, 52)))
rng = np.random.default_rng(1938)
pi = np.pi
CX, CY, R = 400, 596, 330                   # the wheel, in panel pixels
NODES = [(CX + 218 * np.sin(2 * pi * i / 5), CY - 218 * np.cos(2 * pi * i / 5)) for i in range(5)]; NR = 66

def noise(w, h, k):
    n = Image.fromarray((rng.random((h // k + 2, w // k + 2)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC)
    return np.asarray(n, dtype='float32') / 255 - .5

def layer(): m = Image.new('L', (W * S, H * S)); return m, ImageDraw.Draw(m)
def xy(*p): return [v * S for v in p]
def disc(d, x, y, r, v=255): d.ellipse(xy(x - r, y - r, x + r, y + r), fill=v)
def ring(d, x, y, r, w, v=255): d.ellipse(xy(x - r, y - r, x + r, y + r), outline=v, width=max(1, round(w * S)))
def poly(d, pts, v=255): d.polygon([(x * S, y * S) for x, y in pts], fill=v)

light, L = layer(); gold, G = layer(); rust, U = layer()

# sunburst behind the wheel: wedges that thin out towards the rim of the sky
for i in range(40):
    a = 2 * pi * i / 40; w = pi / 40 * .55
    far = 470
    for r0 in np.arange(R + 14, far, 9):
        k = 1 - (r0 - R) / (far - R)
        a0, a1 = a - w * k, a + w * k
        pts = [(CX + r * np.sin(t), CY - r * np.cos(t)) for r, t in ((r0, a0), (r0, a1), (r0 + 3.4 * k + .8, a1), (r0 + 3.4 * k + .8, a0))]
        if all(56 < x < 772 and 214 < y < 962 for x, y in pts): poly(L, pts)

# the turning plate, engraved in rings: thick lines where the light falls, thin ones in the shade
disc(L, CX, CY, R); disc(L, CX, CY, R - 5, 0)
t = np.linspace(0, 2 * pi, 361)
for r in np.arange(118, R - 20, 7.2):
    shine = .5 + .5 * np.cos(2 * (t - 2.25)); shine = shine ** 2.2
    wob = .5 * np.sin(5 * t + r)
    w = .7 + 5.4 * shine
    a = np.stack([CX + (r + wob + w / 2) * np.sin(t), CY - (r + wob + w / 2) * np.cos(t)], 1); b = np.stack([CX + (r + wob - w / 2) * np.sin(t), CY - (r + wob - w / 2) * np.cos(t)], 1)
    for j in range(360): poly(L, [a[j], a[j + 1], b[j + 1], b[j]])
ring(L, CX, CY, R - 11, 2)
for i in range(60):                         # the scale round the rim
    a = 2 * pi * i / 60; big = i % 12 == 6; r1 = R - 14; r0 = r1 - (22 if big else 10 if i % 6 else 15)
    L.line(xy(CX + r0 * np.sin(a), CY - r0 * np.cos(a), CX + r1 * np.sin(a), CY - r1 * np.cos(a)), fill=255, width=(5 if big else 2) * S)
# the orbit the five places sit on, and a dark seat for each
ring(L, CX, CY, 224, 3); ring(L, CX, CY, 212, 3)
for x, y in NODES: disc(L, x, y, NR + 9, 0); ring(L, x, y, NR + 5, 3)

# the planet in the middle, with its ring
disc(L, CX, CY, 112, 0); PR = 70
def saturn(front):
    a = np.linspace(0, 2 * pi, 241); tilt = -.38
    for r, w in ((103, 5), (93, 3), (85, 2)):
        px, py = r * np.cos(a), r * .27 * np.sin(a)
        x = CX + px * np.cos(tilt) - py * np.sin(tilt); y = CY + px * np.sin(tilt) + py * np.cos(tilt)
        for j in range(240):
            if (np.sin(a[j]) > 0) == front: G.line(xy(x[j], y[j], x[j + 1], y[j + 1]), fill=255, width=w * S)
saturn(False)
disc(L, CX, CY, PR + 4, 0); disc(G, CX, CY, PR + 7, 0); disc(L, CX, CY, PR)
for y in np.arange(-PR, PR, 5.4):           # hatched on its dark side
    half = np.sqrt(max(0, PR * PR - y * y)); k = (y / PR + 1) / 2
    x0 = CX + half * (.92 - 1.25 * k); w = 1 + 3.2 * k
    poly(L, [(x0, CY + y), (CX + half, CY + y - w / 2), (CX + half, CY + y + w / 2)], 0)
band = Image.new('L', light.size); ImageDraw.Draw(band)
for d, v in ((L, 0),):                      # a clear band where the ring crosses in front
    a = np.linspace(0, pi, 121); tilt = -.38
    px, py = 94 * np.cos(a), 94 * .27 * np.sin(a); x = CX + px * np.cos(tilt) - py * np.sin(tilt); y = CY + px * np.sin(tilt) + py * np.cos(tilt)
    d.line([(p * S, q * S) for p, q in zip(x, y)], fill=v, width=27 * S)
saturn(True)

# the pointer: a rocket coming in over the top
rx, ry = CX, 236
poly(L, [(rx - 13, ry - 28), (rx, ry + 20), (rx + 13, ry - 28), (rx + 8, ry - 42), (rx - 8, ry - 42)])
poly(U, [(rx - 13, ry - 26), (rx - 27, ry - 50), (rx - 8, ry - 42)]); poly(U, [(rx + 13, ry - 26), (rx + 27, ry - 50), (rx + 8, ry - 42)])
disc(L, rx, ry - 18, 5, 0); disc(G, rx, ry - 18, 4)

# stars, a comet and a crescent moon in the free corners of the sky
def star(d, x, y, r, points=4, inner=.2):
    poly(d, [(x + (r if j % 2 == 0 else r * inner) * np.sin(pi * j / points), y - (r if j % 2 == 0 else r * inner) * np.cos(pi * j / points)) for j in range(2 * points)])
for x, y, r in ((84, 236, 17), (716, 250, 20), (736, 916, 15), (92, 930, 19), (662, 214, 9), (146, 214, 8), (70, 330, 8), (742, 352, 9), (64, 860, 8), (742, 836, 8)): star(L if r != 20 else G, x, y, r)
for _ in range(110):
    x, y = rng.uniform(56, 772), rng.uniform(206, 958)
    if np.hypot(x - CX, y - CY) > R + 26: disc(L, x, y, rng.uniform(1.0, 2.4))
for _ in range(60): disc(L, rng.uniform(60, 2100), rng.uniform(52, 134), rng.uniform(1.0, 2.0))

# the name
f = ImageFont.truetype(os.path.join(out, 'Monoton-Regular.ttf'), 118 * S)
L.rectangle(xy(92, 46, 1180, 140), fill=0)
L.text((100 * S, 24 * S), 'Space Mod', font=f, fill=255)
end = L.textbbox((100 * S, 24 * S), 'Space Mod', font=f)[2] / S
f2 = ImageFont.truetype(os.path.join(out, 'OldStandard-Bold.ttf'), 24 * S)
x = end + 34
for word, yy in (('EIGHT', 52), ('MOVEMENTS,', 82), ('ONE WHEEL', 112)):
    xx = x
    for ch in word: L.text((xx * S, yy * S), ch, font=f2, fill=255); xx += L.textlength(ch, font=f2) / S + 5
print('name ends at', end / 2, 'motto from', x / 2, 'to', xx / 2)

# double rule round the edge, stepped at the corners, with screws
def stepped(m, w):
    s = 30; p = [(m + s, m), (W - m - s, m), (W - m - s, m + s), (W - m, m + s), (W - m, H - m - s), (W - m - s, H - m - s), (W - m - s, H - m), (m + s, H - m), (m + s, H - m - s), (m, H - m - s), (m, m + s), (m + s, m + s)]
    L.line([(x * S, y * S) for x, y in p + p[:2]], fill=255, width=w * S, joint='curve')
stepped(16, 7); stepped(30, 2)
for x, y in ((34, 34), (W - 34, 34), (34, H - 34), (W - 34, H - 34)):
    disc(L, x, y, 12); a = rng.uniform(0, pi); L.line(xy(x - 9 * np.cos(a), y - 9 * np.sin(a), x + 9 * np.cos(a), y + 9 * np.sin(a)), fill=0, width=3 * S)
f3 = ImageFont.truetype(os.path.join(out, 'OldStandard-Bold.ttf'), 22 * S); word = 'UMBERFIELD AUDIO'
xx = W / 2 - (sum(L.textlength(c, font=f3) / S + 7 for c in word) - 7) / 2
for ch in word: L.text((xx * S, 1537 * S), ch, font=f3, fill=255); xx += L.textlength(ch, font=f3) / S + 7

# printed: edges a little uneven, and the ink worn in places
grain = noise(W, H, 3); wear = noise(W, H, 60) + .5 * noise(W, H, 170); speck = noise(W, H, 4) + .6 * noise(W, H, 2)
def printed(m):
    a = np.asarray(m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.7)), dtype='float32') / 255
    a = np.clip((a - .5 + .22 * grain) * 3.2 + .5, 0, 1)
    return (a * (1 - np.clip((speck + wear * .75 - .62) * 9, 0, 1) * .85))[..., None]
yy = np.linspace(0, 1, H)[:, None]
base = NIGHT * (1.10 - .28 * yy[..., None]) + (noise(W, H, 2) * 6 + noise(W, H, 5) * 6 + noise(W, H, 120) * 7)[..., None]
for m, c in ((rust, RUST), (light, IVORY), (gold, YELLOW)):
    a = printed(m); base = base * (1 - a) + (c + (noise(W, H, 3) * 8)[..., None]) * a
Image.fromarray(np.clip(base, 0, 255).astype('uint8')).save(os.path.join(out, 'panel.jpg'), quality=88)
print('figures (window px)', [(round(x / 2, 1), round(y / 2, 1)) for x, y in NODES], 'radius', NR / 2)
