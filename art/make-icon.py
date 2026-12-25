# Draws icon.png and icons/: the ringed planet on its wheel, with one lamp lit. The smallest sizes get a simpler drawing.
#   python3 art/make-icon.py
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
NIGHT, IVORY, YELLOW = (31, 45, 64), (226, 220, 199), (240, 184, 72)
rng = np.random.default_rng(1938); pi = np.pi

def draw(simple):
    N = 2048; c = N / 2
    im = Image.new('RGBA', (N, N)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 40, N - 40, N - 40), 330, fill=NIGHT)
    if not simple: d.rounded_rectangle((92, 92, N - 92, N - 92), 284, outline=IVORY, width=14)
    disc = lambda x, y, r, f: d.ellipse((x - r, y - r, x + r, y + r), fill=f)
    R = 860 if simple else 790
    disc(c, c, R, IVORY)
    if simple: disc(c, c, R - 70, NIGHT)
    else:
        disc(c, c, R - 26, NIGHT)
        t = np.linspace(0, 2 * pi, 361)
        for r in np.arange(330, R - 60, 27):
            w = 4 + 19 * (.5 + .5 * np.cos(2 * (t - 2.25))) ** 2
            a = np.stack([c + (r + w / 2) * np.sin(t), c - (r + w / 2) * np.cos(t)], 1); b = np.stack([c + (r - w / 2) * np.sin(t), c - (r - w / 2) * np.cos(t)], 1)
            for j in range(360): d.polygon([tuple(a[j]), tuple(a[j + 1]), tuple(b[j + 1]), tuple(b[j])], fill=IVORY)
    q = 540
    for i in range(5):
        x, y = c + q * np.sin(2 * pi * i / 5), c - q * np.cos(2 * pi * i / 5)
        disc(x, y, 185, NIGHT); disc(x, y, 158, YELLOW if i == 0 else IVORY)
        if i and not simple: disc(x, y, 142, NIGHT)
    disc(c, c, 300, NIGHT); P = 215 if simple else 195
    tilt = -.38
    def saturn(front, colour, grow=0):
        a = np.linspace(0 if front else pi, pi if front else 2 * pi, 121)
        for r, w in (((285, 62),) if simple else ((292, 24), (252, 17))):
            px, py = r * np.cos(a), r * .27 * np.sin(a)
            d.line([(c + x * np.cos(tilt) - y * np.sin(tilt), c + x * np.sin(tilt) + y * np.cos(tilt)) for x, y in zip(px, py)], fill=colour, width=w + grow, joint='curve')
    saturn(False, YELLOW); disc(c, c, P, IVORY)
    if not simple:
        for y in np.arange(-P, P, 22):
            half = np.sqrt(P * P - y * y); k = (y / P + 1) / 2; w = 4 + 12 * k
            d.polygon([(c + half * (.92 - 1.25 * k), c + y), (c + half, c + y - w / 2), (c + half, c + y + w / 2)], fill=NIGHT)
    saturn(True, NIGHT, 44); saturn(True, YELLOW)
    im = im.resize((1024, 1024), Image.LANCZOS)
    if not simple:                      # the wear of print
        a = np.asarray(im).astype('float32'); n = np.asarray(Image.fromarray((rng.random((343, 343)) * 255).astype('uint8')).resize((1024, 1024), Image.BICUBIC), 'float32') / 255
        m = np.clip((n - .86) * 9, 0, 1)[..., None] * .7; a[..., :3] = a[..., :3] * (1 - m) + np.array(NIGHT) * m; im = Image.fromarray(a.astype('uint8'))
    return im
full, small = draw(False), draw(True)
full.save(os.path.join(root, 'icon.png')); small.resize((64, 64), Image.LANCZOS).save(os.path.join(root, 'icons', 'icon-small.png'))
at = lambda s: (small if s <= 48 else full).resize((s, s), Image.LANCZOS)
sizes = [16, 24, 32, 48, 64, 128, 256]
at(256).save(os.path.join(root, 'icons', 'icon.ico'), sizes=[(s, s) for s in sizes], append_images=[at(s) for s in sizes[:-1]])
at(1024).save(os.path.join(root, 'icons', 'icon.icns'), append_images=[at(s) for s in (16, 32, 64, 128, 256, 512)])
