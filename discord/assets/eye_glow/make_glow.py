"""eye_glow: 흰 코어 + 빨간 원형 후광, 54프레임(클립 구간 중 1번) 주기 맥동 루프 RGBA 프레임을 이 스크립트가 있는 폴더의 .frame에 그린다. composite.json이 frame_dir로 이 폴더를 직접 읽는다.
composite가 loop=true로 양 눈에 붙인다. 실행: python make_glow.py (cwd 무관)."""

import os

import numpy as np
from PIL import Image

SIZE, FPS, COUNT = 384, 24, 54
SPAN = 1.5  # canvas half-width in normalized units (flare can reach 1.5)
RED, WHITE = np.array([255, 28, 18], float), np.array([255, 255, 255], float)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".frame")
os.makedirs(out, exist_ok=True)
for old in os.listdir(out):
    if old.endswith(".png"):
        os.remove(os.path.join(out, old))

y, x = np.mgrid[:SIZE, :SIZE]
dx, dy = SPAN * (x - (SIZE - 1) / 2) / (SIZE / 2), SPAN * (y - (SIZE - 1) / 2) / (SIZE / 2)
r = np.hypot(dx, dy)  # 0 center, 1.5 at canvas edge
fade = np.clip((SPAN - r) / 0.25, 0, 1)  # soft canvas-edge cutoff
for i in range(COUNT):
    p = 0.2 - 0.2 * np.cos(2 * np.pi * i / COUNT)  # 0..0.4..0 over one loop (pulse range = 2/5 of the original)
    halo = (0.45 + 0.55 * p) * np.exp(-(r / (0.30 + 0.70 * p)) ** 2) * fade
    core_r = 0.12 + 0.02 * p
    core = np.clip((core_r + 0.06 - r) / 0.06, 0, 1)
    flare = 0.55 * (0.2 + 0.8 * p) * np.exp(-(r / 0.25) ** 2) * fade  # narrow soft whitish bloom, no spikes
    alpha = np.clip(np.maximum.reduce([halo, core, flare]), 0, 1)
    white = np.maximum(1 - np.clip((r - core_r) / 0.25, 0, 1), np.clip(flare * 1.5, 0, 1))[..., None]  # bloom near-white
    rgb = WHITE * white + RED * (1 - white)
    rgba = np.dstack([rgb, alpha * 255]).round().astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(os.path.join(out, f"{i + 1:03d}.png"))
print(f"eye_glow: {COUNT} frames -> {out}")
