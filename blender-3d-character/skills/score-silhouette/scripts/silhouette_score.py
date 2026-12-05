#!/usr/bin/env python3
"""Score how well a render's silhouette matches a reference drawing (IoU, 0..1).

Usage: silhouette_score.py DRAWING RENDER [--size 512] [--threshold 0] [--mask-out PATH]

Each image becomes a binary silhouette: alpha > 0 when the image has transparency,
otherwise pixels that differ from the corner background colour by more than
--threshold (auto when 0). Both silhouettes are cropped to their bounding box,
scaled to fit a square canvas keeping aspect ratio, bottom-centred (feet on the
ground), then compared with intersection-over-union. Needs numpy and Pillow.
"""
import argparse
import json
import sys

import numpy as np
from PIL import Image


def silhouette(path: str, threshold: float) -> np.ndarray:
    img = Image.open(path)
    if img.mode in ("RGBA", "LA") or "transparency" in img.info:
        alpha = np.asarray(img.convert("RGBA"))[..., 3]
        if alpha.min() < 250:
            return alpha > 0
    rgb = np.asarray(img.convert("RGB")).astype(np.float32)
    h, w, _ = rgb.shape
    k = max(1, min(h, w) // 50)
    corners = np.concatenate([
        rgb[:k, :k].reshape(-1, 3), rgb[:k, -k:].reshape(-1, 3),
        rgb[-k:, :k].reshape(-1, 3), rgb[-k:, -k:].reshape(-1, 3),
    ])
    bg = np.median(corners, axis=0)
    dist = np.linalg.norm(rgb - bg, axis=2)
    if threshold <= 0:
        threshold = max(20.0, float(np.percentile(dist, 50)) + 10.0)
    return dist > threshold


def normalise(mask: np.ndarray, size: int) -> np.ndarray:
    ys, xs = np.nonzero(mask)
    if ys.size == 0:
        raise ValueError("empty silhouette: check the background or --threshold")
    crop = mask[ys.min(): ys.max() + 1, xs.min(): xs.max() + 1]
    h, w = crop.shape
    scale = size / max(h, w)
    nh, nw = max(1, round(h * scale)), max(1, round(w * scale))
    small = Image.fromarray(crop.astype(np.uint8) * 255).resize((nw, nh), Image.NEAREST)
    canvas = np.zeros((size, size), dtype=bool)
    x0 = (size - nw) // 2
    canvas[size - nh:, x0: x0 + nw] = np.asarray(small) > 127
    return canvas


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("drawing")
    ap.add_argument("render")
    ap.add_argument("--size", type=int, default=512)
    ap.add_argument("--threshold", type=float, default=0.0)
    ap.add_argument("--mask-out", help="write a diff image: white=both, red=drawing only, blue=render only")
    a = ap.parse_args()
    try:
        d = normalise(silhouette(a.drawing, a.threshold), a.size)
        r = normalise(silhouette(a.render, a.threshold), a.size)
    except (OSError, ValueError) as e:
        print(json.dumps({"error": str(e)}))
        return 1
    inter = int(np.logical_and(d, r).sum())
    union = int(np.logical_or(d, r).sum())
    iou = inter / union if union else 0.0
    if a.mask_out:
        out = np.zeros((a.size, a.size, 3), dtype=np.uint8)
        out[d & r] = (255, 255, 255)
        out[d & ~r] = (230, 60, 60)
        out[~d & r] = (60, 120, 230)
        Image.fromarray(out).save(a.mask_out)
    print(json.dumps({
        "iou": round(iou, 4),
        "drawing_only_px": int((d & ~r).sum()),
        "render_only_px": int((~d & r).sum()),
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
