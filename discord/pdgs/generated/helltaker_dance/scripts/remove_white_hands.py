"""helltaker_dance: paint the SMALL white slivers sticking out at the arm/hip edges (the big white
hands are kept) with the background colour in rawdata/video/.frame/*.png so the normal cutout removes them. Replaces nothing in the
chain; run it BEFORE postprocess (after a video promote/extract recreates .frame):
  python output/discord/pdgs_dummy/generated/helltaker_dance/scripts/remove_white_hands.py   (from repo root)
Settings: postprocess/cutout.json -> "remove_white_hands" (+ exact_background_colors[0] is the fill)."""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = "output/discord/pdgs_dummy/generated/helltaker_dance"
cfg = json.load(open(f"{ROOT}/postprocess/cutout.json", encoding="utf-8"))
s = cfg["remove_white_hands"]
bg = np.array(cfg["exact_background_colors"][0], np.uint8)
fd = f"{ROOT}/rawdata/video/.frame"
total = 0
for name in sorted(os.listdir(fd)):
    if not name.endswith(".png"):
        continue
    a = np.array(Image.open(f"{fd}/{name}").convert("RGB"))
    lo = a.min(2); sp = a.max(2).astype(int) - lo
    white = (lo > s["min_channel"]) & (sp < s["max_spread"])
    lab, n = ndimage.label(white)
    kill = np.zeros_like(white)
    for i in range(1, n + 1):
        m = lab == i
        if s["min_area"] <= m.sum() <= s["max_area"] and np.where(m)[0].mean() > s["min_centroid_y"]:
            kill |= m
    if kill.any():
        kill = ndimage.binary_dilation(kill, iterations=s["grow_px"])
        a[kill] = bg
        Image.fromarray(a).save(f"{fd}/{name}")
        total += 1
print("cleaned frames:", total)
