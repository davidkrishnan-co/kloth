---
type: audit
area: shop
tags: [kloth/audit, kloth/shop]
audited: 2026-11-30
---
# Shop Overview & Audit

Up: [[Audit Summary]] · Products: `04 Shop/Products/`

Wix Stores, in MYR. 8 SKUs in 2 categories. The shop root is `/category/all-products`; `/shop` returns 404.

| Product | Sub-brand | Price (RM) | Stock | Material |
|---|---|---|---|---|
| [[Batik Phone Pouch]] | Kloth Woman Up | 35 | In | Upcycled denim + batik |
| [[Batik Tote Bag]] | Kloth Woman Up | 45 | In | Upcycled denim + batik |
| [[Essential Pouch with Wrist Strap]] | Kloth Woman Up | 45 | In | Upcycled |
| [[Crossbody Drawstring Bag]] (slug `lala`) | Kloth Woman Up | 70 | In | Upcycled denim |
| [[Batik Laptop Sleeve]] | Kloth Woman Up | 85 | In | Upcycled denim + batik |
| [[Soft Pink Batik Blossom Scarf]] | Kloth Wear | 139 | **Out** | 100% rPET, GRS, 9 bottles |
| [[Soft Purple Batik Blossom Scarf]] | Kloth Wear | 139 | In | same |
| [[Soft Yellow Batik Blossom Scarf]] | Kloth Wear | 139 | In | same |

## What's good
- Each product carries an impact line ("supports 1 to 3 Kloth Woman Up ladies", "2 pieces of unwanted denim", "9 plastic bottles").
- Clear care, shipping (ships within 3 days) and returns info.

## Issues
| # | Issue | Fix |
|---|---|---|
| S1 | Malformed Product schema on 3 of 8 pages | Remove `"` inch marks; retest |
| S2 | No meta descriptions; generic product titles | Use "Upcycled Denim Batik Tote Bag, Handmade by Women \| Kloth" style |
| S3 | **Policy conflict:** "All online sales are FINAL…" and then "Products may be exchanged within 30 days" | Rewrite as one clear policy, checked against the Consumer Protection Act |
| S4 | No reviews, no "who made this" maker story per item | Add maker first-name/photo cards (with consent) and enable reviews |
| S5 | The "Batik (Inspired)" scarf is called "Batik" in its title | Say "Batik-inspired print" in the title too |
| S6 | No B2B path from the shop ("Want 200 of these with your logo?") | Add a bulk/corporate CTA on every product page |
| S7 | Shop isn't linked to Google Merchant Center / free listings | Connect Wix to Google Merchant Center |
| S8 | Many product images have no alt | Describe colour, material, use |

Strategic note: retail is a showcase, not the business. Keep it small and beautiful, and make every product page a door to corporate orders.
