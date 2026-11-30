---
type: audit
area: technical-seo
tags: [kloth/audit]
audited: 2026-11-30
---
# Audit: Technical SEO

Up: [[Audit Summary]]

**Platform:** Wix (Wix Stores, Wix Blog, Wix Members). Multilingual is switched on, with hreflang en-gb and x-default. HTTPS is enforced, and `http` and the bare domain both 301 to `https://www`. The old domain kloth.com.my 301s to the .com. A Google Search Console verification meta tag is present.

## What's fine
- One canonical host, with self-referencing canonicals on every page
- robots.txt is the Wix default, with a sitemap declared
- Sitemap index has 7 child sitemaps and 38 URLs; every URL returns 200
- Server-side rendering works, so all copy is in the HTML
- Homepage HTML arrived in about 0.8 s from this test location

## Issues
| # | Issue | Severity | Fix |
|---|---|---|---|
| T1 | **klothcircularity.sg doesn't resolve (NXDOMAIN)** but is linked from Founders' Foreword, Bin Map and Blog. A lapsed domain anyone can register is a brand-hijack and phishing risk | 🔴 High | Register it now and 301 it to the .com (or a /singapore page); remove the links in the meantime |
| T2 | Broken internal link `/recyclableitem` → 404 (Penang post) | 🟠 Med | Fix the link; add a Wix 301 from `/recyclableitem` to `/recyclableitems` |
| T3 | **Member profile pages are in the sitemap**, including personal staff accounts (`/profile/<user>/profile`); two are set to `index` | 🟠 Med | Wix Members → set profiles private or noindex, or remove the Members Area if it isn't used |
| T4 | Malformed Product JSON-LD on 3 of 8 product pages (laptop sleeve, tote, purple scarf), probably the unescaped `"` inch marks in descriptions | 🟠 Med | Replace `"` with "in" in product descriptions; check with the Rich Results Test |
| T5 | Blog hashtag pages are live and crawlable (`/blog/hashtags/SHEeconomy` is a typo variant) | 🟡 Low | Noindex hashtag pages; fix the typo tag |
| T6 | Non-descriptive slugs: `/about-2`, `/educationalworkshops`, `/sustainablemerchandiseandapparel`, `/recyclableitems`, `/product-page/lala`, `/product-page/pouch` | 🟡 Low | Rename to `/about`, `/workshops`, `/sustainable-uniforms-merchandise`, `/what-can-you-recycle`, and set 301s for every change |
| T7 | `/about` and `/shop` 404, though users will guess them | 🟡 Low | 301 both |
| T8 | Homepage HTML is about **1 MB** with 103 images (logo carousels) | 🟡 Low | Trim the carousels and lazy-load; check Core Web Vitals in [[Audit - Search Console]] |
| T9 | `<meta name="keywords" content="Business, tagline">`, a template leftover | 🟡 Low | Clear it in Wix SEO settings |
| T10 | Only WebSite schema on the home page; no Organization or LocalBusiness | 🟠 Med | Add Organization JSON-LD (logo, sameAs socials, founders, foundingDate 2013-12-11, address) |

PageSpeed Insights wasn't measured: the public API rate-limited (HTTP 429). Run it from the browser or read Core Web Vitals in Search Console.
