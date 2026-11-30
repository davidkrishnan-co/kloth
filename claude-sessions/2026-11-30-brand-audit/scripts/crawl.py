"""Crawl klothcircularity.com via its sitemaps; save HTML + a JSON summary per page."""
import json, re, sys, os, html, urllib.request, concurrent.futures as cf
from html.parser import HTMLParser

OUT = sys.argv[1]
ROOT = "https://www.klothcircularity.com"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131 Safari/537.36"}
os.makedirs(os.path.join(OUT, "pages"), exist_ok=True)


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.status, r.geturl(), r.read().decode("utf-8", "replace")


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0; self.parts = []; self.h = []; self.cur = None
        self.links = []; self.imgs = []; self.meta = {}; self.title = ""; self.in_title = False
    def handle_starttag(self, t, a):
        a = dict(a)
        if t in ("script", "style", "noscript", "svg"): self.skip += 1
        if t == "title": self.in_title = True
        if t in ("h1", "h2", "h3", "h4"): self.cur = [t, ""]
        if t == "a" and a.get("href"): self.links.append(a["href"])
        if t == "img": self.imgs.append({"src": a.get("src", ""), "alt": a.get("alt")})
        if t == "meta":
            k = a.get("name") or a.get("property")
            if k: self.meta[k] = a.get("content", "")
        if t == "link" and a.get("rel") in ("canonical",): self.meta["canonical"] = a.get("href")
        if t == "html": self.meta["lang"] = a.get("lang")
    def handle_endtag(self, t):
        if t in ("script", "style", "noscript", "svg"): self.skip = max(0, self.skip - 1)
        if t == "title": self.in_title = False
        if self.cur and t == self.cur[0]:
            self.h.append((self.cur[0], " ".join(self.cur[1].split()))); self.cur = None
    def handle_data(self, d):
        if self.in_title: self.title += d
        if self.skip: return
        if self.cur: self.cur[1] += d
        s = d.strip()
        if s: self.parts.append(s)


def sitemap_urls():
    _, _, idx = get(ROOT + "/sitemap.xml")
    out = {}
    for sm in re.findall(r"<loc>([^<]+)</loc>", idx):
        _, _, body = get(sm)
        name = sm.rsplit("/", 1)[-1].replace("-sitemap.xml", "")
        for block in re.findall(r"<url>(.*?)</url>", body, re.S):
            loc = re.search(r"<loc>([^<]+)</loc>", block).group(1)
            lm = re.search(r"<lastmod>([^<]+)</lastmod>", block)
            out[html.unescape(loc)] = {"sitemap": name, "lastmod": lm.group(1) if lm else None}
    return out


def crawl(url):
    try:
        st, final, body = get(url)
    except Exception as e:
        return url, {"error": str(e)}
    p = Text(); p.feed(body)
    slug = re.sub(r"[^a-z0-9]+", "_", url.replace(ROOT, "").lower()).strip("_") or "home"
    with open(os.path.join(OUT, "pages", slug + ".html"), "w") as f: f.write(body)
    ld = re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', body, re.S)
    text = "\n".join(p.parts)
    with open(os.path.join(OUT, "pages", slug + ".txt"), "w") as f: f.write(text)
    return url, {
        "status": st, "final": final, "slug": slug, "bytes": len(body),
        "title": p.title.strip(), "meta": p.meta, "headings": p.h,
        "imgs": len(p.imgs), "imgs_no_alt": sum(1 for i in p.imgs if not i["alt"]),
        "links": sorted(set(p.links)), "jsonld": [j.strip()[:3000] for j in ld],
        "words": len(text.split()),
    }


urls = sitemap_urls()
urls.setdefault(ROOT, {"sitemap": "home"})
res = {}
with cf.ThreadPoolExecutor(8) as ex:
    for u, r in ex.map(crawl, list(urls)):
        r.update(urls.get(u, {})); res[u] = r
json.dump(res, open(os.path.join(OUT, "crawl.json"), "w"), indent=1)
print(len(res), "pages")
for u, r in sorted(res.items(), key=lambda x: (x[1].get("sitemap", ""), x[0])):
    print(r.get("sitemap"), r.get("status"), r.get("words"), u, "|", r.get("title", "")[:80])
