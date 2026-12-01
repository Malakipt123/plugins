---
name: find-winning-products
description: >-
  Use when the user wants TikTok Shop products to promote as an affiliate, asks
  "what should I sell / post about on TikTok Shop", or shares a Kalodata,
  FastMoss or TikTok Shop analytics export. Filters for fast revenue growth with
  few creators, scores each product, and returns a 10–15 item shortlist.
---

# Find Winning Products

Goal: products whose sales are rising **now** while few creators cover them, so a new faceless account can still win views and commissions.

## Inputs

- A product-analytics source: Kalodata (used in the source workflow), FastMoss, TikTok Shop Affiliate Center, or a CSV export the user pastes.
- Market (US, UK, …) and niches the user will not touch.

If no data source is reachable, ask the user to export the table; never invent sales figures.

## Filters (start here, loosen only if < 10 results)

| Field | Setting | Why |
| --- | --- | --- |
| Date range | Yesterday (or last 1–3 days) | Catch momentum, not old winners |
| Revenue growth rate | ≥ 100 % | Demand is accelerating |
| Creator count | ≤ 150 | Room for a new account |
| Commission | ≥ 5 % and ≥ ~$5 per sale | Worth the video cost |
| Ad-backed videos | Majority of top videos run ads | Brand is paying to push affiliate content |

## Score each candidate (0–2 each, keep ≥ 7 of 10)

1. **Visual** – the product looks good static in a styled scene (furniture, beauty tools, gadgets).
2. **Obvious benefit** – the value reads in 3 seconds without a person demonstrating it.
3. **Margin** – commission per sale in dollars, not just percent.
4. **Brand push** – the seller runs ads / GMV Max on affiliate videos.
5. **Policy-safe** – not a restricted category (health claims, supplements, weapons, adult, kids' products with safety claims).

## Output

A table: product, link, price, commission % and $, 1-day revenue growth, creator count, score, one-line hook idea. Then recommend the top 10–15 to send to `make-product-video`.

## Don'ts

- Don't claim income or conversion rates; report the data only.
- Don't pick products whose only appeal needs a human demo (fit, taste, skin results) — an AI clip cannot show it honestly.
