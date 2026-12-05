---
name: score-silhouette
description: >-
  Use when comparing a Blender (or any) render of a character or object with a
  reference drawing, concept art or photo, or when a 3D build loop needs a
  numeric "how close is it" score. Runs scripts/silhouette_score.py to get an
  IoU from 0 to 1 and a red/blue diff image of where the shapes disagree.
---

# Score Silhouette

Objective check for "does the model look like the drawing?". Compares outlines only — not colour, texture or detail — so use it for proportions and pose.

## Run

```sh
python3 scripts/silhouette_score.py drawing.png render_front.png --mask-out diff_front.png
# {"iou": 0.92, "drawing_only_px": 812, "render_only_px": 405}
```

Needs `numpy` and `Pillow` (ask the user before installing them).

- Render with a **transparent background** (Film → Transparent in Blender) so the mask comes from alpha. Otherwise the script uses the corner colour as background; pass `--threshold` if the mask is wrong.
- Render with the **same camera view** as the drawing (front drawing → front orthographic camera).
- Both silhouettes are cropped, scaled and bottom-aligned, so camera distance does not matter; pose and proportions do.

## Read the result

| IoU | Meaning |
| --- | --- |
| ≥ 0.90 | Matches; move on to detail and materials |
| 0.75–0.90 | Right idea; fix the regions in the diff |
| < 0.75 | Proportions or pose are off |

Diff image: **red** = in the drawing but missing from the model (add volume there); **blue** = model sticks out where the drawing has nothing (remove or shrink). Fix the largest region first, re-render, re-score. Report the score after every iteration.
