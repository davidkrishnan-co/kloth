---
type: audit
area: analytics
tags: [kloth/audit, kloth/metrics]
period: 2026-11-01 → 2026-11-30 (vs Oct 2–31)
source: Wix dashboard › Analytics › Highlights, captured 2026-11-30 via Claude in Chrome
raw: "[[2026-11-30 wix-analytics-handoff]]"
---
# Audit: Wix Analytics (last 30 days)

Up: [[Audit Summary]] · Raw capture: [[2026-11-30 wix-analytics-handoff]] (local only: `08 Assets/wix/` is git-ignored) · Full search data: [[Audit - Search Console]]

> The percentage changes were captured without a direction (up or down), apart from ChatGPT's obvious rise. Check the dashboard before quoting any of them as growth.

## Snapshot
| Metric | Value | Change |
|---|---|---|
| Sessions | **5,563** | 11% |
| Unique visitors | **4,146** | 11% |
| Pages per session | 1.7 | 2% |
| Avg session duration | 4m 30s | 5% |
| Bounce rate | 57.8% | 0% |
| Clicks to contact | **10** (≈ 0.18% of sessions) | 17% |
| "User queries on AI" (Wix metric) | 308 | 29% |

## Where visitors come from
| Source | Sessions | Share |
|---|---|---|
| Google organic | 2,912 | 52% |
| Direct | 2,010 | 36% |
| ChatGPT | 151 | 3% (≈ +2,057%) |
| Everything else | ~490 | 9% |

Social, email and paid bring almost nothing: no email campaigns were sent and no ads ran.

## What they visit
| Page | Sessions | Share of sessions |
|---|---|---|
| **/bin-map** | **3,603** | **≈ 65%** |
| Homepage | 1,478 | 27% |
| /recyclableitems | 1,325 | 24% |

## Search (from Wix's Google Search Console feed, to 27 Nov)
1,294 clicks from Google search in the period.

| Query | Clicks | Impr. | Avg pos. |
|---|---|---|---|
| kloth cares | 47 | 190 | **1.2** |
| kloth | 26 | 119 | **6.6** |
| kloth bin near me | 12 | 96 | 1.2 |

## Shop funnel
5,563 sessions → 57 product views (~1%) → 1 add-to-cart → 1 checkout → **0 orders**. MYR 0 sales.

## Blog
3 recent posts got 7–13 views each in the month, with 9–39 s average read time. Blog traffic is negligible.

## What this means
1. **Kloth's website is a bin finder.** About two-thirds of visits are members of the public looking for a bin. That public need is the site's real search asset, and nearly all of that traffic leaves without seeing a B2B service.
2. **B2B conversion is close to zero:** 10 contact clicks a month. The B2B pages aren't where the traffic is, and the bin pages don't route anyone toward them.
3. **The brand does rank for its own name**, which corrects [[Audit - Off-site Presence]]: "kloth cares" is #1.2 and "kloth bin near me" #1.2. The bare word **"kloth" averages #6.6** because unrelated "Kloth" businesses, Klotho and "cloth" dictionary pages compete for it. Lean on **"Kloth Cares"** and **"Kloth Circularity"** as the searchable names.
4. **AI assistants are a new channel:** ChatGPT sent 151 sessions, about 20× the previous month. How Kloth is described in AI answers is now worth managing. Pull Wix's **AI Visibility Overview** and keep the facts consistent ([[Audit - Brand Consistency]]); AI answers repeat whichever version they find.
5. **Retail isn't selling:** no orders in 30 days. This confirms that the shop should be a showcase and a lead source, not a revenue line ([[Shop Overview]]).
6. **Measurement gaps:** click tracking is off, session recordings aren't started, and there's no goal for form submissions or WhatsApp clicks.

## Still to pull
- [ ] AI Visibility Overview
- [ ] Sessions by country (MY vs SG)
- [ ] Daily sessions (seasonality, campaign spikes)
- [ ] Full Search Console query and page lists (see [[Audit - Search Console]])
- [ ] Shop sales for the last 12 months (is November typical?)
