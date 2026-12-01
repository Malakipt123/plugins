---
name: make-product-video
description: >-
  Use when the user has a TikTok Shop product (photo, screenshot or link) and
  wants a short faceless AI product video: place the product in a styled scene,
  write the image-to-video prompt, generate 5–10 s clips (Kling, Higgsfield,
  Veo or similar), and add on-screen text and the AI-generated label.
---

# Make Product Video

Pipeline from the source workflow: **product image → styled scene image → video prompt → AI clip → text overlay**. Bottom-of-funnel: the viewer already wants the thing; show it clearly and point to the orange cart.

## 1. Styled scene image

Take the official product photo (keep it faithful — no changed colours, sizes or features). Ask an image model for a minimal edit, for example:

> Place this couch in a modern, bright living room. Keep the couch exactly as shown. Zoom out a little so the whole couch is in frame. Vertical 9:16.

Check the result against the original: shape, colour, logos, number of parts. Regenerate if anything differs — a misleading render is a policy and refund problem.

## 2. Video prompt

Write one camera move plus light motion, nothing the product cannot really do:

```
Slow cinematic push-in on [product] in [scene], soft natural daylight,
subtle [steam / curtain movement / reflections], product stays unchanged,
photorealistic, 9:16, 10 seconds, no people, no text.
```

Variants to A/B: orbit, top-down reveal, close-up detail pan.

## 3. Generate

Use the video tool the user has (Kling 3.x image-to-video in the source workflow; Higgsfield, Veo, Runway work the same way). Generate 2–3 takes, pick the one where the product never morphs. Estimate credit cost before batch runs and confirm with the user.

## 4. Finish in TikTok

- Text overlay: price/deal + one benefit, e.g. "40% OFF today · fits 5 people". Large, top third, ≤ 7 words.
- Link the product via the Shop/affiliate cart.
- **Turn on the "AI-generated content" label.** TikTok requires it for realistic AI video; unlabelled AI content can be removed and the account penalised.
- Caption: honest, no fake reviews, no "I bought this" when nobody did.

## Output

For each product: scene-image prompt, video prompt, chosen clip, overlay text, caption, and a checklist line "AI label on ✅".
