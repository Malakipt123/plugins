---
name: plan-shop-pipeline
description: >-
  Use when the user wants to scale or automate a faceless TikTok Shop affiliate
  account: daily posting schedule, batching product research and video
  generation, a bot (Discord/Telegram/cron) that runs the steps, or handing
  posting to an assistant. Produces a realistic plan with costs and checks.
---

# Plan Shop Pipeline

Turn `find-winning-products` and `make-product-video` into a repeatable daily loop.

## Daily loop (≈ 1 hour once set up)

1. **Morning research** – run the product filters, keep 10–15 products.
2. **Batch generation** – one scene image + 2–3 clips per product; pick the best.
3. **Post** – 8–10 videos/day per account, spaced through the day; AI label on every post.
4. **Review (weekly)** – kill products with no sales after ~10 videos; double down on the ones that sell.

## Automation options

| Level | What runs automatically | Human step |
| --- | --- | --- |
| 0 – manual | nothing | everything |
| 1 – scripted | research export + prompt writing | generate, review, post |
| 2 – bot | a bot takes a product link, returns finished clips (Discord/Telegram, or Jarvis) | review + post |
| 3 – assistant | bot + a paid assistant posts across accounts | weekly review |

Keep a human review before every post: AI clips morph products, and the account owner is liable for what is shown.

## Rules to put in the plan

- Follow TikTok Shop affiliate and AI-content policies; label AI content; no fake testimonials or before/after claims.
- Several accounts are allowed only within TikTok's rules for the user's region — check before scaling, don't evade bans.
- Track real numbers (cost per video, views, clicks, commissions). Treat income claims from creators and courses as marketing, not forecasts.
- API keys for video/image tools come from environment variables or the tool's OAuth, never from files in the repo.

## Output

A one-page plan: daily schedule, tools and monthly cost estimate, automation level chosen, what the bot does, review checklist, and the metrics to track.
