---
type: index
tags: [kloth/website]
generated: "2026-11-30"
---
# Site Inventory

Everything in the sitemap at https://www.klothcircularity.com/sitemap.xml on 2026-11-30
(38 URLs). Built on **Wix**. Regenerate with `scripts/build_inventory.py`.

Up: [[00 Home]] · [[Audit Summary]]

| Type | Note | Words | Meta description | Images w/o alt | Issues |
|---|---|---|---|---|---|
| page | [[Page - about-2]] | 427 | **no** | 1 | 4 |
| page | [[Page - bin-map]] | 121 | yes | 2 | 2 |
| page | [[Page - blog]] | 406 | **no** | 1 | 2 |
| page | [[Page - contact]] | 147 | **no** | 1 | 2 |
| page | [[Page - educationalworkshops]] | 251 | **no** | 1 | 3 |
| page | [[Page - home]] | 237 | yes | 20 | 5 |
| page | [[Page - our-story]] | 126 | **no** | 3 | 3 |
| page | [[Page - privacypolicy]] | 796 | **no** | 1 | 2 |
| page | [[Page - recyclableitems]] | 202 | yes | 8 | 5 |
| page | [[Page - recycling]] | 303 | **no** | 10 | 2 |
| page | [[Page - recyclingprocess]] | 218 | yes | 12 | 5 |
| page | [[Page - sustainablemerchandiseandapparel]] | 444 | **no** | 7 | 3 |
| page | [[Page - upcycling]] | 423 | **no** | 10 | 2 |
| shop-category | [[Page - category all-products]] | 151 | **no** | 18 | 2 |
| shop-category | [[Page - category kloth-wear]] | 146 | **no** | 8 | 2 |
| shop-category | [[Page - category kloth-woman-up]] | 171 | **no** | 12 | 2 |
| product | [[Batik Laptop Sleeve]] | 360 | **no** | 9 | 3 |
| product | [[Batik Phone Pouch]] | 391 | **no** | 5 | 2 |
| product | [[Batik Tote Bag]] | 378 | **no** | 9 | 3 |
| product | [[Crossbody Drawstring Bag]] | 354 | **no** | 4 | 2 |
| product | [[Essential Pouch with Wrist Strap]] | 361 | **no** | 5 | 2 |
| product | [[Soft Pink Batik Blossom Scarf]] | 325 | **no** | 4 | 2 |
| product | [[Soft Purple Batik Blossom Scarf]] | 323 | **no** | 7 | 3 |
| product | [[Soft Yellow Batik Blossom Scarf]] | 323 | **no** | 4 | 2 |
| blog-post | [[Driving ESG Forward- How KPKT & SWCorp Malaysia Champion Sustainable Corporate Gifting]] | 981 | **no** | 5 | 3 |
| blog-post | [[How Pre-loved Banquet Tablecloths Can Bring Smiles to Children- An Initiative by Kloth Cir]] | 976 | **no** | 6 | 3 |
| blog-post | [[Kloth Circularity Denim Reimagined for a Better Future]] | 781 | **no** | 4 | 2 |
| blog-post | [[Kloth Circularity Joins Closed-Loop Partners Network to Revolutionise Circular Economy Pra]] | 1029 | **no** | 1 | 3 |
| blog-post | [[Kloth Circularity Reduces Clothing and Fabric Waste in Perak with Fabric Recycling Bins]] | 918 | **no** | 5 | 3 |
| blog-post | [[OCBC Bank (Malaysia) Berhad Unveils Songket-Inspired Corporate Uniforms Crafted from Recyc]] | 714 | **no** | 2 | 3 |
| blog-post | [[Penang Joins Malaysia’s Growing Fabric Recycling Movement with Kloth Cares]] | 1059 | **no** | 3 | 3 |
| blog-post | [[Secure Disposal of Uniforms and Brand-Sensitive Items into Alternative Fuel]] | 862 | **no** | 4 | 3 |
| blog-post | [[Sustainable Corporate Gifts in Malaysia- From Textile Waste to Real Impact]] | 1031 | **no** | 5 | 3 |
| blog-post | [[Textile Circularity Workshops & Sustainability Awareness Sessions for CSR & ESG]] | 1110 | **no** | 1 | 3 |
| blog-post | [[Truly Malaysian Heritage and Sustainability Showcase—Kloth Circularity at Expo Osaka 2025]] | 1101 | **no** | 4 | 3 |
| member-profile | [[Page - profile davidkrishnan97 profile]] | 84 | **no** | 1 | 4 |
| member-profile | [[Page - profile k-ishita profile]] | 83 | **no** | 1 | 4 |
| member-profile | [[Page - profile klothcares profile]] | 345 | **no** | 4 | 4 |

## URLs that exist but are not in the sitemap
- `/blog/hashtags/SHEconomy`, `/blog/hashtags/SHEeconomy` (typo), `/blog/hashtags/RisingwithSHEconomy`, `/blog/hashtags/SupportLokal` — thin Wix hashtag archives, return 200
- Shop root: there is no `/shop` (404); the "Shop" nav item points to `/category/all-products`

## Broken / dead
- `/recyclableitem` (missing "s") → **404**, linked from the Penang blog post
- `http://klothcircularity.sg` → **domain does not resolve (NXDOMAIN)**, linked from Founders' Foreword, Bin Map and Blog
- `/about` → 404 (the real page is `/about-2`)

## Live query (needs the Dataview plugin)
```dataview
TABLE type, words, issue_count AS "issues", images_missing_alt AS "no-alt imgs"
FROM "03 Website" OR "04 Shop" OR "05 Content"
WHERE url
SORT issue_count DESC
```
