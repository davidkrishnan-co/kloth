# 2026-11-30 · Brand audit & Obsidian brain

- `Kloth/`: the Obsidian vault. Open this folder as a vault; start at `00 Home.md`.
- `scripts/crawl.py`: crawls klothcircularity.com from its sitemaps → `_raw/`
- `scripts/build_inventory.py`: regenerates the per-page, product and post notes and `Site Inventory.md`

Re-run:

    python3 -I scripts/crawl.py _raw
    python3 -I scripts/build_inventory.py _raw Kloth

Not covered in this session: Google Search Console and the logged-in browser profile
(no access from the cloud container). See `Kloth/02 Audit/Audit - Search Console.md`.
