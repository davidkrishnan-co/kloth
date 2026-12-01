"""Shared content for the Kloth Singapore Google Ads plan (keywords, ads, assets, budget)."""

FX = 3.20  # MYR per SGD, placeholder; update on launch day

# ---------- Campaigns & ad groups ----------
# (campaign, ad group, default max CPC S$, status note, keywords)
AD_GROUPS = [
    ("SG | Brand", "Brand", 1.50, "Always on (recommended)", [
        "kloth", "kloth singapore", "kloth circularity", "kloth wear", "kloth merchandise",
    ]),
    ("SG | Sustainable Merch & Apparel", "1. Sustainable merchandise", 4.50, "Live in windows", [
        "sustainable corporate merchandise", "eco friendly corporate merchandise",
        "sustainable merchandise supplier", "eco friendly merchandise singapore",
        "sustainable merchandise singapore", "recycled corporate merchandise",
        "sustainable branded merchandise", "eco friendly promotional products",
        "custom eco friendly merchandise", "green corporate merchandise",
        "sustainable swag", "eco friendly swag", "rpet merchandise",
        "recycled plastic bottle merchandise",
    ]),
    ("SG | Sustainable Merch & Apparel", "2. Eco corporate gifts", 5.00, "Live in windows", [
        "eco friendly corporate gifts", "sustainable corporate gifts",
        "eco corporate gifts singapore", "eco friendly corporate gifts singapore",
        "sustainable corporate gifts singapore", "recycled corporate gifts",
        "sustainable client gifts", "eco friendly employee appreciation gifts",
        "green corporate gifts supplier", "corporate gifts made from recycled materials",
        "eco friendly door gifts", "sustainable door gifts corporate event",
    ]),
    ("SG | Sustainable Merch & Apparel", "3. ESG / CSR", 4.00, "Live in windows", [
        "esg corporate gifts", "csr merchandise", "csr corporate gifts",
        "sustainable event giveaways", "eco friendly event giveaways singapore",
        "eco friendly conference merchandise", "zero waste corporate gifts",
        "carbon conscious corporate gifts", "sustainability event souvenirs",
    ]),
    ("SG | Sustainable Merch & Apparel", "4. rPET apparel & uniforms", 3.50, "Live in windows", [
        "rpet t shirt", "rpet polo shirt", "recycled polo shirt",
        "recycled polyester polo shirt", "eco friendly polo shirt singapore",
        "custom recycled t shirts", "recycled t shirt printing",
        "recycled polyester t shirt printing", "eco friendly corporate t shirts",
        "eco friendly event t shirts", "sustainable custom t shirts corporate",
        "sustainable corporate uniforms", "eco friendly uniforms singapore",
        "recycled polyester uniforms", "rpet uniforms",
        "corporate uniform made from recycled plastic bottles",
        "sustainable sports jersey corporate event",
    ]),
    ("SG | Sustainable Merch & Apparel", "5. rPET products", 3.00, "Live in windows", [
        "recycled lanyards", "rpet lanyards", "eco friendly lanyard printing",
        "rpet tote bag custom", "recycled tote bag printing",
        "eco friendly custom bags corporate", "recycled polyester caps custom",
        "sustainable custom caps", "rpet cap", "rpet scarf corporate",
    ]),
    ("SG | Sustainable Merch & Apparel", "6. Seasonal: CNY & year-end", 5.00, "Live in windows", [
        "sustainable chinese new year corporate gifts", "eco friendly cny corporate gifts",
        "eco friendly cny gifts", "sustainable cny gifts",
        "sustainable year end corporate gifts", "eco friendly year end gifts",
    ]),
    ("SG | Sustainable Merch & Apparel", "6b. Seasonal: Christmas (PAUSED)", 5.00,
     "Paused: enable only if production lead time is short enough for Christmas delivery", [
        "eco friendly christmas corporate gifts", "sustainable christmas corporate gifts",
    ]),
]

# ---------- Negatives ----------
NEGATIVES = [
    ("Freebies & DIY", ["free", "diy", "how to make", "template", "ideas"],
     "Shared list, all non-brand. Review 'ideas' after December: if search terms show real buyers using it, remove."),
    ("Jobs", ["job", "jobs", "vacancy", "career", "careers", "hiring", "internship", "salary"], "Shared list"),
    ("Marketplaces & retail", ["shopee", "lazada", "taobao", "carousell", "qoo10", "amazon", "aliexpress", "temu"], "Shared list"),
    ("Other Kloth services", ["clothes recycling", "recycling bin", "donate clothes", "clothes donation",
                              "textile recycling", "recycling near me", "recycling point"],
     "Shared list. These are Kloth services, but not this campaign's goal."),
    ("Price hunters (test)", ["cheap", "cheapest", "murah", "wholesale cheap", "lowest price"],
     "Shared list. Kloth isn't competing on price."),
    ("Personal occasions", ["wedding", "birthday", "baby", "kids", "for him", "for her", "girlfriend", "boyfriend"],
     "Shared list. 'Door gifts' searches in SG are often weddings."),
    ("Research only", ["what is", "meaning", "definition", "pdf", "essay", "wikipedia", "statistics"], "Shared list"),
    ("Other markets", ["malaysia", "kl", "kuala lumpur", "johor", "penang"], "Shared list. Singapore campaign only."),
    ("Second-hand", ["second hand", "used", "thrift", "preloved"], "Shared list"),
    ("Brand (non-brand campaign only)", ["kloth"], "Keeps brand searches in the Brand campaign."),
    ("Brand campaign only", ["cloth", "clothes", "clothing"],
     "Stops exact match [kloth] picking up 'cloth' as a close variant."),
]

# ---------- Ads (responsive search ads) ----------
COMMON_H = [
    "Made From Recycled Bottles", "500,900+ Bottles Recycled", "2026 APEC BCG Award Winner",
    "RRM Gold Rating by TÜV SÜD", "GRS Certificate on Request", "43+ Corporate Clients",
    "Sewn In-House, Fully Custom", "Enquire for a Custom Quote",
]
ADS = [
    # ad group, angle, headlines (<=30), descriptions (<=90), path1, path2
    ("Brand", "Brand", [
        "Kloth Official Site", "Kloth Singapore", "Kloth Circularity",
        "Sustainable Corporate Merch", "rPET Tees, Polos & Uniforms",
    ] + COMMON_H[:6] + ["Enquire for a Custom Quote"], [
        "Official site of Kloth. Sustainable merchandise, apparel and uniforms. Enquire today.",
        "Custom rPET tees, polos, uniforms, lanyards, bags and caps, sewn in-house to your brand.",
        "Scored Gold in the Responsible Recycling Mark (RRM) by TÜV SÜD. GRS cert on request.",
        "Over 500,900 plastic bottles recycled into textiles. Trusted by 43+ corporate clients.",
    ], "kloth", "singapore"),
    ("1. Sustainable merchandise", "A: Recycled-bottle story", [
        "Sustainable Corporate Merch", "Custom rPET Merchandise", "Sustainable Swag, Done Right",
        "Your Logo on Recycled Fabric", "Brand Merch With Real Impact", "Eco Merch for Singapore Teams",
    ] + COMMON_H, [
        "Corporate merchandise and apparel made from recycled plastic bottles. Enquire for a quote.",
        "Over 500,900 plastic bottles recycled into textiles. Trusted by 43+ corporate clients.",
        "Custom rPET tees, polos, uniforms, lanyards, bags and caps, sewn in-house to your brand.",
        "2026 APEC BCG Award winner. Gold in the TÜV SÜD Responsible Recycling Mark (RRM).",
    ], "sustainable", "merchandise"),
    ("1. Sustainable merchandise", "B: Credentials", [
        "Certified Sustainable Merch", "2026 APEC BCG Award Winner", "RRM Gold Rating by TÜV SÜD",
        "MISA Awards 2023 Winner", "GRS Certificate on Request", "Sustainable Corporate Merch",
        "Merch That Passes ESG Checks", "43+ Corporate Clients", "Made From Recycled Bottles",
        "Sewn In-House, Fully Custom", "Enquire for a Custom Quote", "Custom rPET Merchandise",
    ], [
        "Scored Gold in the Responsible Recycling Mark (RRM) by TÜV SÜD. GRS cert on request.",
        "One of three winners of the 2026 APEC Bio-Circular-Green (BCG) Award.",
        "RRM Gold supports Singapore's CORA assessment of recycling in the Closed-Loop network.",
        "Custom rPET tees, polos, uniforms, lanyards, bags and caps, sewn in-house to your brand.",
    ], "certified", "merchandise"),
    ("2. Eco corporate gifts", "A: Recycled-bottle story", [
        "Eco Corporate Gifts Singapore", "Sustainable Corporate Gifts", "Gifts Made From Recycled PET",
        "Eco Client & Staff Gifts", "Door Gifts From Recycled PET",
    ] + COMMON_H, [
        "Corporate gifts made from recycled plastic bottles, customised with your branding.",
        "Over 500,900 plastic bottles recycled into textiles. Trusted by 43+ corporate clients.",
        "Lanyards, totes, caps, scarves, tees and polos in rPET, sewn in-house to your brand.",
        "2026 APEC BCG Award winner. Gold in the TÜV SÜD Responsible Recycling Mark (RRM).",
    ], "eco", "corporate-gifts"),
    ("2. Eco corporate gifts", "B: Credentials", [
        "Award-Winning Eco Gifts", "2026 APEC BCG Award Winner", "RRM Gold Rating by TÜV SÜD",
        "GRS Certificate on Request", "Sustainable Corporate Gifts", "Eco Corporate Gifts Singapore",
        "MISA Awards 2023 Winner", "43+ Corporate Clients", "Made From Recycled Bottles",
        "Enquire for a Custom Quote", "Sewn In-House, Fully Custom",
    ], [
        "Scored Gold in the Responsible Recycling Mark (RRM) by TÜV SÜD. GRS cert on request.",
        "One of three winners of the 2026 APEC Bio-Circular-Green (BCG) Award.",
        "Corporate gifts made from recycled plastic bottles, customised with your branding.",
        "RRM Gold supports Singapore's CORA assessment of recycling in the Closed-Loop network.",
    ], "eco", "gifts"),
    ("3. ESG / CSR", "ESG brief", [
        "ESG-Aligned Corporate Gifts", "CSR & ESG Merchandise", "Meet Your ESG Gifting Brief",
        "Low-Waste Event Giveaways", "Sustainable Event Merch",
    ] + COMMON_H, [
        "Gifts that fit your ESG or CSR brief, made from recycled bottles with certified processes.",
        "Scored Gold in the Responsible Recycling Mark (RRM) by TÜV SÜD. GRS cert on request.",
        "Over 500,900 plastic bottles recycled into textiles. Impact data you can report on.",
        "One of three winners of the 2026 APEC Bio-Circular-Green (BCG) Award.",
    ], "esg", "csr-gifts"),
    ("4. rPET apparel & uniforms", "Apparel", [
        "rPET Tees, Polos & Uniforms", "Custom rPET Polo Shirts", "Recycled Round Neck T-Shirts",
        "Sustainable Corporate Uniforms", "Event Tees From Recycled PET", "Uniforms From Recycled Bottles",
    ] + COMMON_H, [
        "rPET round neck and polo t-shirts and uniforms, designed and sewn in-house to your brand.",
        "Each uniform shirt is made from 19 recycled plastic bottles. Enquire for a custom quote.",
        "Scored Gold in the Responsible Recycling Mark (RRM) by TÜV SÜD. GRS cert on request.",
        "Over 500,900 plastic bottles recycled into textiles. Trusted by 43+ corporate clients.",
    ], "rpet", "apparel"),
    ("5. rPET products", "Products", [
        "rPET Lanyards, Bags & Caps", "Recycled Lanyards & Totes", "Custom rPET Tote Bags",
        "Recycled Polyester Caps", "Custom rPET Merchandise",
    ] + COMMON_H, [
        "Lanyards, totes, caps and scarves made from recycled plastic bottles, with your branding.",
        "Over 500,900 plastic bottles recycled into textiles. Trusted by 43+ corporate clients.",
        "Scored Gold in the Responsible Recycling Mark (RRM) by TÜV SÜD. GRS cert on request.",
        "2026 APEC BCG Award winner. Sewn in-house and customised for corporate orders.",
    ], "rpet", "products"),
    ("6. Seasonal: CNY & year-end", "Seasonal", [
        "Sustainable CNY Corporate Gift", "Eco Year-End Corporate Gifts", "Plan Your CNY Gifts Early",
        "Eco CNY Gifts for Clients", "CNY Gifts From Recycled PET",
    ] + COMMON_H, [
        "Order CNY corporate gifts early. Sustainable, custom-branded and made from recycled PET.",
        "Lanyards, totes, caps, scarves, tees and polos in rPET, sewn in-house to your brand.",
        "Scored Gold in the Responsible Recycling Mark (RRM) by TÜV SÜD. GRS cert on request.",
        "Over 500,900 plastic bottles recycled into textiles. Trusted by 43+ corporate clients.",
    ], "cny", "corporate-gifts"),
]

CALLOUTS = ["Made From Recycled PET", "Sewn In-House", "GRS Cert on Request", "2026 APEC BCG Award",
            "RRM Gold by TÜV SÜD", "Custom Branding", "500,900+ Bottles Recycled", "ESG & CSR Friendly"]
SNIPPETS = ("Types", ["rPET Round Neck Tees", "rPET Polo Shirts", "Corporate Uniforms", "Lanyards",
                      "Tote Bags", "Caps", "Scarves"])
SITELINKS = [
    ("Request a Quote", "Send us your brief", "Quantity, timing and branding", "/contact"),
    ("Sustainable Merchandise", "Lanyards, bags, caps, scarves", "Customised with your branding",
     "/sustainablemerchandiseandapparel"),
    ("rPET Tees & Polos", "Round neck and polo t-shirts", "Made from recycled bottles",
     "New Singapore landing page (to build)"),
    ("Our Impact & Awards", "APEC BCG Award 2026, RRM Gold", "GRS certificate on request",
     "Page to confirm (e.g. about / impact page)"),
]

# ---------- Budget windows ----------
# (window, dates, weekdays, brand S$/day, non-brand S$/day, note)
WINDOWS = [
    ("Window 1: December", "Thu 3 Dec - Mon 14 Dec 2026", 8, 3, 37,
     "Year-end slowdown starts 15 Dec. Treat as a data and tracking-check window."),
    ("Window 2: January", "Mon 4 Jan - Fri 15 Jan 2027", 10, 3, 53,
     "Peak CNY ordering (CNY is Sat 6 Feb 2027). Gets the larger share."),
    ("Reserve", "Decide by Wed 20 Jan 2027", 0, 0, 0,
     "S$240 held back. Extend January (18-29 Jan) if it performs, or run after CNY (from 15 Feb)."),
]
TOTAL_ENVELOPE = 1120  # 2 windows x 14 days x S$40
