from content import *
bad = []
for ag, angle, H, D, p1, p2 in ADS:
    if not 3 <= len(H) <= 15: bad.append((ag, angle, "headline count", len(H)))
    if len(set(H)) != len(H): bad.append((ag, angle, "dup headline"))
    if not 2 <= len(D) <= 4: bad.append((ag, angle, "desc count", len(D)))
    bad += [(ag, "H", h, len(h)) for h in H if len(h) > 30]
    bad += [(ag, "D", d, len(d)) for d in D if len(d) > 90]
    bad += [(ag, "path", p, len(p)) for p in (p1, p2) if len(p) > 15]
bad += [("callout", c) for c in CALLOUTS if len(c) > 25]
bad += [("snippet", s) for s in SNIPPETS[1] if len(s) > 25]
for t, d1, d2, u in SITELINKS:
    if len(t) > 25 or len(d1) > 35 or len(d2) > 35: bad.append(("sitelink", t, len(t), len(d1), len(d2)))
print(bad or "all within limits")
