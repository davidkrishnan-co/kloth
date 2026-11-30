# Handoff: Kloth brand audit → next session

Written 30 Nov 2026 at the end of the first brand-audit session.

## State
- Vault: `claude-sessions/2026-11-30-brand-audit/Kloth/` (76 notes). The user also keeps a copy at
  `/Users/davidkrishnan/Documents/Cowork Files/Kloth` on their Mac and opens it in Obsidian.
- Branch: `claude/eloquent-noether-54kj8b`. Only the first commit (`b2c8234`, 73 notes) reached GitHub.
- Not pushed from the first session:
  - The first push (`b2c8234`) **worked**. Later pushes from the same session failed with HTTP 403. The cause isn't
    confirmed: the GitHub tools reported a non-kloth account as linked, but that may not be the identity git
    pushes use. It could also be an expired or changed token.
  - Separately, the safety check blocked commits that contained analytics data.
  - Unpushed items:
  - the `CLAUDE.md` rule "launch Claude from the Kloth vault folder first"
  - `02 Audit/Audit - Wix Analytics.md` (new), plus Search Console analysis and updates to Summary,
    Action Plan, Home, Off-site Presence and Browser Profile
  - `.gitignore` entries that keep raw analytics exports (`08 Assets/wix/`, `08 Assets/gsc/`) local
  These are in `kloth-unpushed-2026-11-30.zip`, sent to the user.

## Before anything else in the new session
1. Check the GitHub link with `get_me`. kloth work must use **davidkrishnan-co**; the user doesn't want any other
   account used here. If another account shows, tell the user before pushing.
2. Restore the unpushed files from the zip if they aren't on the branch yet, then commit and push. If the push
   gives 403, report it; don't retry repeatedly.
3. Raw exports aren't in git. The user re-adds their original Wix and Search Console files to `08 Assets/` locally.

## Done
- Crawl of all 38 sitemap URLs; full audit (technical SEO, on-page SEO, content, consistency, accessibility, shop, off-site)
- Wix Analytics (30 days) and Search Console Performance (3 months) analysed

## Open
- Search Console: Indexing, Core Web Vitals, Links, queries 101–1,000
- Wix AI Visibility Overview; Google Business Profile, Meta, LinkedIn, domain registrar (see `Audit - Browser Profile`)
- Register `klothcircularity.sg` (urgent; see `Action Plan`)

## Standing rules
- When a reply gives the user Mac terminal commands (and only then), the first one is
  `cd "/Users/davidkrishnan/Documents/Cowork Files/Kloth" && claude`
- One-way valve: see `CLAUDE.md`.
