---
type: audit
area: accessibility-ux
tags: [kloth/audit]
audited: 2026-11-30
---
# Audit: Accessibility & UX

Up: [[Audit Summary]]

Based on server-rendered HTML, not a full assistive-technology test. Run a manual pass in the browser (see [[Audit - Browser Profile]]).

| # | Issue | Fix |
|---|---|---|
| A1 | 208 images with no alt; many with file-name alts. The client and media logo walls are unreadable to screen readers | Name every logo; mark decorative icons `alt=""` deliberately |
| A2 | Key information exists only as images: milestones, SDGs, BT2T diagram, stats icons | Add real text alongside |
| A3 | White text on pink `#E33292` ≈ 4.0:1 contrast, which fails WCAG AA for body text | Use magenta `#BB0179` (≈ 6.1:1) for buttons with small text |
| A4 | Carousels and sliders ("1/3", "1/8") auto-advance; the homepage video needs "press and hold enter" to play | Add a pause control and normal play controls |
| A5 | No heading hierarchy on 7 core pages | Add one H1 per page; use H2/H3 in order |
| A6 | Nav labels mix structure and items: "Our Story" holds "History & Milestones" + "Founders' Foreword"; "Solutions" holds four services; "Log In" sits in the main nav | Group by audience (see the IA in [[Audit - Content & Messaging]]); drop Log In unless members use it |
| A7 | The bin map needs a tutorial video to use | Postcode search on load, list view, "use my location" |
| A8 | The contact form is the only channel; there's no phone or WhatsApp | Add a WhatsApp Business click-to-chat |
| A9 | Product booklet is a flipbook embed | Also offer a PDF download (with a form for leads) |
