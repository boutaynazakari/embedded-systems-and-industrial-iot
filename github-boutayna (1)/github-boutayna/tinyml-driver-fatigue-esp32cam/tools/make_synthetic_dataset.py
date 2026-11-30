"""Jeu d'images SYNTHÉTIQUE (yeux ouverts / fermés dessinés) pour tester la chaîne complète sans dataset réel.
Ne sert PAS à mesurer une performance réelle.   python tools/make_synthetic_dataset.py --n 200
"""
import argparse
import os

import numpy as np
from PIL import Image, ImageDraw


def face(drowsy, rng, size=96):
    img = Image.new("L", (size, size), int(rng.integers(60, 200)))
    d = ImageDraw.Draw(img)
    cx, cy = size // 2 + int(rng.integers(-4, 5)), size // 2 + int(rng.integers(-4, 5))
    d.ellipse([cx - 30, cy - 38, cx + 30, cy + 38], fill=int(rng.integers(150, 230)))     # visage
    for ex in (cx - 14, cx + 14):
        ey = cy - 8
        if drowsy:
            d.line([ex - 8, ey, ex + 8, ey + int(rng.integers(-1, 2))], fill=30, width=2)  # yeux fermés
        else:
            d.ellipse([ex - 8, ey - 5, ex + 8, ey + 5], fill=255)
            d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=20)                          # yeux ouverts
    d.line([cx - 9, cy + 20, cx + 9, cy + 20], fill=60, width=2)
    arr = np.asarray(img, dtype=np.float32) + rng.normal(0, 6, (size, size))
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data")
    ap.add_argument("--n", type=int, default=200, help="images par classe et par split (train)")
    a = ap.parse_args()
    rng = np.random.default_rng(0)
    for split, n in (("train", a.n), ("val", a.n // 4), ("test", a.n // 4)):
        for cls in ("alert", "drowsy"):
            os.makedirs(f"{a.out}/{split}/{cls}", exist_ok=True)
            for i in range(n):
                face(cls == "drowsy", rng).save(f"{a.out}/{split}/{cls}/{i:04d}.png")
    print("Jeu synthétique créé dans", a.out)
