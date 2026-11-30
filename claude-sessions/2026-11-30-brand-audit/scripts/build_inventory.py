"""Generate per-page, per-product and per-post notes for the Obsidian vault from _raw/crawl.json.

Usage: python3 -I scripts/build_inventory.py _raw Kloth
Hand-written notes elsewhere in the vault are never touched; only the generated
folders below are rewritten.
"""
import json, os, re, sys, collections

RAW, VAULT = sys.argv[1], sys.argv[2]
d = json.load(open(os.path.join(RAW, "crawl.json")))
ROOT = "https://www.klothcircularity.com"
GENERIC_DESC = "Established in 2017"
NAV_NOISE = {"top of page", "bottom of page", "Home", "Our Story", "History & Milestones",
             "Founders' Foreword", "Solutions", "Recycling", "Upcycling",
             "Sustainable Apparel & Merchandise", "Educational Workshops", "Log In", "Blog",
             "Contact", "Privacy Policy", "Shop", "Bin Map", "Follow Us On Social Media",
             "Malaysia", "Singapore", "© 2026 Kloth Circularity. All Rights Reserved."}

titles = collections.Counter(r.get("title") for r in d.values())


def kind(u, r):
    sm = r.get("sitemap", "")
    if "/post/" in u: return "blog-post"
    if "/product-page/" in u: return "product"
    if "/category/" in u: return "shop-category"
    if "/profile/" in u: return "member-profile"
    return "page"


def issues(u, r):
    out = []
    m = r.get("meta", {})
    desc = m.get("description")
    if not desc: out.append("No meta description")
    elif desc.startswith(GENERIC_DESC) and u.rstrip("/") != ROOT: out.append("Reuses the homepage meta description")
    if desc and GENERIC_DESC in desc: out.append("Meta description says 'Established in 2017' (site elsewhere says 2013)")
    t = r.get("title", "")
    if len(t) > 60: out.append(f"Title is {len(t)} characters (truncates in Google at ~60)")
    if titles[t] > 1: out.append(f"Title duplicated on {titles[t]} URLs")
    if "⁠" in t: out.append("Title starts with an invisible U+2060 character")
    h1 = [h for h in r.get("headings", []) if h[0] == "h1"]
    if not h1: out.append("No H1")
    if len(h1) > 1: out.append(f"{len(h1)} H1s")
    if r.get("imgs_no_alt"): out.append(f"{r['imgs_no_alt']} of {r['imgs']} images have no alt text")
    if kind(u, r) == "member-profile": out.append("Member profile page is in the sitemap (thin, not useful to index)")
    if kind(u, r) == "product":
        ok = True
        for j in r.get("jsonld", []):
            try: json.loads(j)
            except Exception: ok = False
        if not ok: out.append("Product structured data (JSON-LD) is malformed — no rich results")
    if "about-2" in u: out.append("Slug '/about-2' is a Wix leftover; /about returns 404")
    return out


def body_text(slug):
    p = os.path.join(RAW, "pages", slug + ".txt")
    if not os.path.exists(p): return ""
    seen, keep = set(), []
    for line in open(p):
        s = line.strip()
        if not s or s in NAV_NOISE or s in seen: continue
        seen.add(s); keep.append(s)
    return "\n".join(keep[1:])  # first line is the <title>


def fm(dct):
    lines = ["---"]
    for k, v in dct.items():
        if isinstance(v, list):
            lines.append(f"{k}:"); lines += [f"  - {json.dumps(x, ensure_ascii=False)}" for x in v]
        else:
            lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    lines.append("---")
    return "\n".join(lines)


def note_name(u, r):
    t = r.get("title", "").replace("⁠", "").split(" | ")[0].strip() or r["slug"]
    if kind(u, r) in ("page", "shop-category", "member-profile"):
        path = u.replace(ROOT, "").strip("/") or "home"
        t = "Page - " + path.replace("/", " ")
    return re.sub(r'[\\/:*?"<>|#^\[\]]', "-", t)[:90]


FOLDERS = {"page": "03 Website/Pages", "shop-category": "03 Website/Pages",
           "member-profile": "03 Website/Pages", "product": "04 Shop/Products",
           "blog-post": "05 Content/Blog Posts"}
for f in set(FOLDERS.values()):
    os.makedirs(os.path.join(VAULT, f), exist_ok=True)
    for old in os.listdir(os.path.join(VAULT, f)):
        if old.endswith(".md"): os.remove(os.path.join(VAULT, f, old))

rows = []
for u, r in sorted(d.items()):
    k = kind(u, r); name = note_name(u, r); iss = issues(u, r)
    m = r.get("meta", {})
    meta = {"type": k, "url": u, "title_tag": r.get("title", "").replace("⁠", "[U+2060]"),
            "meta_description": m.get("description") or "", "h1": [h[1] for h in r["headings"] if h[0] == "h1"],
            "words": r.get("words"), "images": r.get("imgs"), "images_missing_alt": r.get("imgs_no_alt"),
            "sitemap_lastmod": r.get("lastmod") or "", "issue_count": len(iss), "audited": "2026-11-30",
            "tags": ["kloth/website", f"kloth/{k}"]}
    if k == "product":
        b = open(os.path.join(RAW, "pages", r["slug"] + ".html")).read()
        pm = re.search(r'"price":"?([\d.]+)', b); st = re.search(r"schema.org/(InStock|OutOfStock)", b)
        meta["price_myr"] = float(pm.group(1)) if pm else None
        meta["availability"] = st.group(1) if st else ""
        txt = body_text(r["slug"])
        meta["sub_brand"] = "Kloth Wear" if "rPET" in txt else "Kloth Woman Up"
    if k == "blog-post":
        for j in r.get("jsonld", []):
            try: o = json.loads(j)
            except Exception: continue
            if o.get("@type") == "BlogPosting":
                meta["published"] = o.get("datePublished", "")[:10]; meta["modified"] = o.get("dateModified", "")[:10]
    heads = "\n".join(f"{'  ' * (int(h[0][1]) - 1)}- **{h[0].upper()}** {h[1]}" for h in r["headings"] if h[1])
    body = body_text(r["slug"])
    links_up = "[[Audit - On-page SEO]] · [[Site Inventory]]" if k != "blog-post" else "[[Content Strategy]] · [[Audit - On-page SEO]]"
    md = f"""{fm(meta)}
# {name}

> Live URL: {u}
> Up: {links_up}

## Issues found (auto-checked 2026-11-30)
{chr(10).join('- [ ] ' + i for i in iss) or '- None found by the automated checks'}

## Heading outline
{heads or '_No headings in the server-rendered HTML._'}

## Page copy (snapshot, 2026-11-30)
<details><summary>Expand</summary>

{body}

</details>

## Notes
-
"""
    path = os.path.join(VAULT, FOLDERS[k], name + ".md")
    open(path, "w").write(md)
    rows.append((k, name, u, len(iss), r.get("words"), r.get("imgs_no_alt"), bool(m.get("description"))))

order = ["page", "shop-category", "product", "blog-post", "member-profile"]
rows.sort(key=lambda x: (order.index(x[0]), x[1]))
table = "\n".join(f"| {k} | [[{n}]] | {w} | {'yes' if dsc else '**no**'} | {a} | {i} |"
                  for k, n, u, i, w, a, dsc in rows)
inv = f"""---
type: index
tags: [kloth/website]
generated: "2026-11-30"
---
# Site Inventory

Everything in the sitemap at https://www.klothcircularity.com/sitemap.xml on 2026-11-30
({len(rows)} URLs). Built on **Wix**. Regenerate with `scripts/build_inventory.py`.

Up: [[00 Home]] · [[Audit Summary]]

| Type | Note | Words | Meta description | Images w/o alt | Issues |
|---|---|---|---|---|---|
{table}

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
"""
open(os.path.join(VAULT, "03 Website", "Site Inventory.md"), "w").write(inv)
print(len(rows), "notes written")
