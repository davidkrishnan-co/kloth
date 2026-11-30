---
type: audit
area: search-console
status: done (Performance report); Indexing, Core Web Vitals and Links still to pull
period: 2026-08-28 → 2026-11-27 (3 months, web search)
property: https://www.klothcircularity.com/ (URL-prefix)
tags: [kloth/audit, kloth/metrics]
---
# Audit: Google Search Console

Up: [[Audit Summary]] · Related: [[Audit - Wix Analytics]], [[Audit - On-page SEO]]

> The raw export (top 100 of 1,000 queries, all 39 pages, 161 countries, daily data) is kept locally at `08 Assets/gsc/` and is **git-ignored**. The analysis below is what's committed.

## Headline numbers (3 months)
| Clicks | Impressions | CTR | Avg position |
|---|---|---|---|
| **9.36K** (~100/day) | **93.2K** | **10%** | **5.3** |

- **Malaysia** gets 8,877 clicks (95%), average position 4.2. **Singapore** gets only **320 clicks**, average position **8.4**: SG is close to invisible in search.
- **Mobile** gets 7,444 clicks (80%), average position 4.4. Desktop sits at position 8.6.
- Clicks are steady day to day, with no growth or decline trend. Average position improved sharply from about 10–13 (28–31 Aug) to about 4.5 from 1 Sep onward. Something changed around 1 Sep; check what it was (a site update, or a shift in which queries the site shows for).

## Queries: what people search for when they find Kloth
Of the top 100 queries (3,883 clicks):

| Segment | Queries | Clicks | Impressions | Note |
|---|---|---|---|---|
| **Branded** (kloth, kloth cares, kloth bin…) | 22 | **2,709 (70%)** | 10.9K | Positions 1.0–1.7, apart from bare "kloth" |
| **Non-branded** | 78 | 1,174 (30%) | 13.7K | Almost all "recycle clothes / bin near me" |
| ↳ **Malay** (baju, tong, tempat, derma, kitar semula…) | 22 | 242 | 3.6K | No BM page exists |
| ↳ **Chinese** (衣服回收站 near me) | 1 | 28 | 331 | No ZH page exists |
| ↳ **Donation intent** (donate, donation box, derma, charity) | 13 | 212 | 2.8K | Kloth recycles; it isn't a charity. Say so clearly |
| **B2B queries** (uniforms, corporate gifts, disposal) | ~0 | ~0 | — | **None appear in the top 100** (only "upcycling workshop" with 6 clicks and "textile recycling malaysia" with 6) |

Top branded queries: kloth cares (742 clicks, #1.1) · kloth (460, **#6.5**, 5.5K impressions, 8% CTR) · kloth bin near me (334, #1.3) · kloth circularity (247, #1.0) · kloth cares bin (239, #1.6).

### Biggest non-branded opportunities (high impressions, position 3–8)
| Query | Clicks | Impr. | Pos. |
|---|---|---|---|
| recycle bin near me | 46 | 1,343 | 4.4 |
| clothes donation near me | 28 | 637 | 5.7 |
| clothes recycle bin near me | 73 | 547 | 3.6 |
| donation box near me | 40 | 481 | 3.7 |
| recycle clothes bin near me | 9 | 391 | **8.3** |
| tempat recycle baju near me | 14 | 372 | 3.7 |
| tong recycle baju near me | 9 | 350 | 4.4 |
| tempat buang baju terpakai near me | 24 | 347 | 4.2 |
| recycle box near me | 6 | 332 | 4.6 |
| donate clothes near me | 14 | 307 | 6.0 |

Also worth noting:
- **Host-brand searches:** "shell recycle bin" (219 impressions), "aeon recycle bin", "pink recycling bin penang location". People look for bins by the shop or petrol station that hosts them, which makes a case for host pages ("Kloth Cares bins at Shell / AEON").
- **Location searches:** "kloth cares bin johor bahru", "kloth bin location". Per-state bin pages would capture these.
- **Mismatched intent:** "pillow recycling near me" (pillows aren't accepted), plus junk queries ("yes", "ya").

## Pages
| Page | Clicks | Impr. | CTR | Pos. | Read |
|---|---|---|---|---|---|
| /bin-map | **5,998 (64%)** | 63.5K | 9.4% | 4.5 | The site's search engine |
| / (home) | 2,138 | 31.5K | 6.8% | 5.8 | |
| /recyclableitems | 765 | 15.8K | 4.9% | 5.9 | |
| Penang post | 134 | 5.0K | 2.7% | 6.7 | Ranks as a bin-location page |
| /contact | 125 | 3.6K | 3.5% | 2.5 | |
| **/recycling** | 110 | **8.2K** | **1.3%** | 5.7 | **CTR problem:** no meta description |
| Perak post | 57 | 4.7K | 1.2% | 6.4 | Same pattern as the Penang post |
| /recyclingprocess | 49 | 3.2K | 1.5% | 2.6 | Duplicate title "Kloth Cares" |
| **/about-2** | 21 | 1.7K | **1.3%** | 3.0 | No description, weak title |
| Corporate gifts post | 34 | 1.4K | 2.4% | **9.0** | The only B2B page with reach |
| /upcycling | 31 | 828 | 3.7% | 5.1 | B2B |
| /sustainablemerchandiseandapparel | **17** | 749 | 2.3% | 6.7 | B2B, nearly invisible |
| Secure Disposal post (Special Care) | **3** | **36** | — | 5.4 | B2B, invisible |
| OCBC uniforms post | 16 | 494 | 3.2% | 5.0 | Best proof point, nearly invisible |

**Search finds the public bin-finding side of Kloth, not the B2B side.** All the B2B pages and posts together (uniforms, upcycling, gifts, disposal, OCBC, workshops, KPKT) drew **about 130 clicks in 3 months, roughly 1.4% of search clicks.**

### 404s that still get search traffic (no redirects)
| URL | Clicks/Impr. | Fix |
|---|---|---|
| /product-page/saree-passport-cover | 9 / 140 (+ "saree passport" query) | Restock, or 301 to Kloth Woman Up category |
| /product-page/tumbler-bag | 0 / 80 | 301 to category |
| /kloth-cares | 0 / 1 | 301 to /recycling (people do try this URL) |
| 4 old Penang-post slugs, 1 old OCBC slug | 1–2 each | 301 each to the live post. **Changing a Wix slug without adding a 301 loses traffic** |

## Search appearance
- **Product snippets:** 53 clicks / 1,061 impressions, so product rich results do appear for the products whose structured data is valid. Fixing the 3 broken ones ([[Audit - Technical SEO|T4]]) adds to this.
- **Merchant listings:** 3 / 5, almost nothing. Connect Google Merchant Center ([[Shop Overview|S7]]).

## What to do with this (added to [[Action Plan]])
1. **Rewrite titles and meta descriptions for the high-impression, low-CTR pages first:** /recycling (8.2K impressions at 1.3%), /about-2, the Penang and Perak posts, and /recyclingprocess.
2. **Make /bin-map the best "clothes recycling bin near me" page in Malaysia:** add a proper H1, an FAQ ("Can I donate?", "What's accepted?", "Is it free?"), and state-level bin lists as text.
3. **Bahasa Melayu bin pages:** 22 Malay queries already reach the site with no BM content. Start with `/ms/bin-map` and `/ms/recyclableitems`; hreflang is already in place.
4. **Answer donation intent honestly:** a short "Recycling vs donating" section, so people searching "donation box near me" become bin users rather than bounces.
5. **Build B2B pages that can rank:** Special Care Recycling, sustainable uniforms, corporate gifts. They get essentially no search traffic now.
6. **Add 301s for the 8 dead URLs.**
7. **Singapore:** position 8.4 and 320 clicks. A /singapore page with SG bin locations is needed.

## Still to pull
- [ ] Indexing → Pages (indexed count, why pages are excluded; check whether `/profile/` pages are indexed)
- [ ] Experience → Core Web Vitals
- [ ] Links (top linking sites)
- [ ] Is there also a Domain property?
- [ ] Queries 101–1,000 (export as CSV)
