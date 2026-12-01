from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from content import *

wb = Workbook()
HDR = PatternFill("solid", fgColor="A0226E"); HF = Font(bold=True, color="FFFFFF")
INPUT = PatternFill("solid", fgColor="FFF2CC")
thin = Side(style="thin", color="DDDDDD")

def sheet(title, headers, widths, first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = title
    ws.append(headers)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
        c = ws.cell(1, i); c.fill = HDR; c.font = HF; c.alignment = Alignment(wrap_text=True, vertical="center")
    ws.freeze_panes = "A2"
    return ws

def finish(ws):
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = Border(bottom=thin)

# --- Budget
ws = sheet("Budget", ["Item", "Dates", "Weekdays live", "Brand S$/day", "Non-brand S$/day",
                      "Total S$/day", "Window max S$", "Total RM/day", "Window max RM",
                      "Clicks (low)", "Clicks (high)", "Enquiries (low)", "Enquiries (high)", "Notes"],
           [22, 26, 9, 9, 10, 9, 10, 10, 11, 9, 9, 10, 10, 60], first=True)
r = 2
for name, dates, days, b, nb, note in WINDOWS:
    ws.append([name, dates, days, b, nb, f"=D{r}+E{r}", f"=C{r}*F{r}" if days else 240,
               f"=ROUND(F{r}*$B$12,0)", f"=ROUND(G{r}*$B$12,0)",
               f"=ROUND(G{r}/$B$14,0)", f"=ROUND(G{r}/$B$13,0)",
               f"=ROUND(J{r}*$B$15,0)", f"=ROUND(K{r}*$B$16,0)", note])
    r += 1
ws.append(["Total envelope", "", "", "", "", "", "=SUM(G2:G4)", "", "=SUM(I2:I4)",
           "=SUM(J2:J3)", "=SUM(K2:K3)", "=SUM(L2:L3)", "=SUM(M2:M3)",
           "Same total as 2 windows x 14 days x S$40 = S$1,120. Clicks/enquiries exclude the reserve."])
ws.cell(5, 1).font = Font(bold=True)
ws.append([])
ws.append(["Alternative (flat S$40)", "Both windows at S$40/day weekdays", 18, 3, 37, "=D7+E7", "=C7*F7",
           "=ROUND(F7*$B$12,0)", "=ROUND(G7*$B$12,0)", "", "", "", "",
           "If the client wants to keep S$40/day as a hard daily cap: S$720 max, no reserve."])
ws.append([]); ws.append([]); ws.append([])
ws.append(["ASSUMPTIONS (yellow = edit)"]); ws.cell(11, 1).font = Font(bold=True)
for label, val in [("MYR per SGD (update at launch)", FX), ("CPC low S$", 2.5), ("CPC high S$", 6.0),
                   ("Enquiry rate (with high CPC)", 0.03), ("Enquiry rate (with low CPC)", 0.05)]:
    ws.append([label, val]); ws.cell(ws.max_row, 2).fill = INPUT
ws["B15"].number_format = ws["B16"].number_format = "0%"
ws.append([])
ws.append(["Note: Google can spend up to 2x the daily budget on a busy day. Set end dates on each window "
           "and check spend daily. Enter budgets in RM, because the account bills in MYR."])
finish(ws)

# --- Settings
ws = sheet("Campaign settings", ["Setting", "SG | Brand", "SG | Sustainable Merch & Apparel", "Why"],
           [30, 32, 40, 60])
rows = [
    ("Account", "Existing account (Kloth Malaysia Sdn. Bhd., MYR)", "Same", "Targeting Singapore from a Malaysian account is fine."),
    ("Campaign type / goal", "Search, Leads", "Search, Leads", ""),
    ("Networks", "Google Search only", "Google Search only", "Turn OFF Search Partners and Display Network."),
    ("Location", "Singapore", "Singapore", ""),
    ("Location option", "Presence: people in or regularly in", "Presence: people in or regularly in",
     "Critical. The default 'Presence or interest' would show ads to people in Malaysia searching about Singapore."),
    ("Language", "English", "English", ""),
    ("Daily budget", "S$3 (enter in RM)", "S$37 Dec / S$53 Jan (enter in RM)", "See Budget tab."),
    ("Bidding", "Manual CPC, max S$1.50", "Manual CPC, ad-group max CPC (Keywords tab)",
     "Too little data for smart bidding. Revisit at 15-20 conversions."),
    ("Ad schedule", "All days, all hours", "Mon-Fri 08:00-19:00 (account time zone)",
     "Check the account time zone is GMT+8 (same for MY and SG)."),
    ("Start / end dates", "Start 3 Dec, no end date", "3-14 Dec; then 4-15 Jan",
     "Set end dates so the windows switch off on their own."),
    ("Conversion goal", "Contact form submission (primary)", "Contact form submission (primary)",
     "WhatsApp click: secondary (reported, not bid on)."),
    ("Auto-apply recommendations", "Off", "Off", "Stops Google adding broad match or raising budgets."),
    ("Broad match", "Off", "Off", "Phrase and exact only during the test."),
    ("Auto-created assets", "Off", "Off", "Keep claims to the approved wording."),
]
for row in rows: ws.append(row)
finish(ws)

# --- Keywords
ws = sheet("Keywords", ["Campaign", "Ad group", "Keyword", "Match type", "Max CPC S$", "Max CPC RM", "Status"],
           [32, 32, 48, 11, 11, 11, 50])
for camp, ag, cpc, status, kws in AD_GROUPS:
    for k in kws:
        for mt, fmt in (("Exact", f"[{k}]"), ("Phrase", f'"{k}"')):
            r = ws.max_row + 1
            ws.append([camp, ag, fmt, mt, cpc, f"=ROUND(E{r}*Budget!$B$12,2)", status])
finish(ws); ws.auto_filter.ref = ws.dimensions

# --- Negatives
ws = sheet("Negatives", ["Theme", "Negative keyword", "Match type", "Apply to", "Notes"], [28, 26, 11, 36, 60])
for theme, words, note in NEGATIVES:
    apply = ("SG | Brand only" if theme == "Brand campaign only" else
             "SG | Sustainable Merch & Apparel" if theme.startswith("Brand (") else
             "Shared list: SG | Sustainable Merch & Apparel")
    for w in words:
        ws.append([theme, w, "Phrase", apply, note])
finish(ws); ws.auto_filter.ref = ws.dimensions

# --- Ads
H = ["Ad group", "Angle", "Final URL", "Path 1", "Path 2"] + [f"Headline {i}" for i in range(1, 16)] + \
    [f"Description {i}" for i in range(1, 5)]
ws = sheet("Ads (RSA)", H, [26, 18, 30, 12, 14] + [26] * 15 + [44] * 4)
for ag, angle, hs, ds, p1, p2 in ADS:
    url = "https://www.klothcircularity.com/sustainablemerchandiseandapparel (swap to SG page when live)"
    ws.append([ag, angle, url, p1, p2] + hs + [""] * (15 - len(hs)) + ds + [""] * (4 - len(ds)))
ws.append([])
ws.append(["Pinning: none. Let Google test combinations. Every headline and description is checked against Google's 30/90 character limits."])
finish(ws)

# --- Assets
ws = sheet("Assets", ["Asset type", "Text", "Description line 1", "Description line 2", "Final URL / note"],
           [18, 30, 34, 34, 50])
for c in CALLOUTS: ws.append(["Callout", c, "", "", "Account level"])
ws.append(["Structured snippet", SNIPPETS[0] + ": " + ", ".join(SNIPPETS[1]), "", "", "Account level"])
for t, d1, d2, u in SITELINKS: ws.append(["Sitelink", t, d1, d2, u])
ws.append(["Business name", "Kloth", "", "", ""])
ws.append(["Logo", "Kloth logo (square)", "", "", ""])
ws.append(["Call / WhatsApp asset", "Not used at launch", "", "",
           "Website form is the goal. Put the SG WhatsApp button on the landing page instead."])
ws.append(["Note", "Sitelinks must point to different pages. Two are ready now; two need pages built or confirmed.", "", "", ""])
finish(ws)

# --- Timeline
ws = sheet("Timeline & checklist", ["When", "Task", "Owner", "Done?"], [26, 90, 16, 8])
for row in [
    ("Tue 1 - Wed 2 Dec", "Confirm 'Contact form submission' conversion action exists and fires (submit a test enquiry; check Tag Assistant / Conversions status).", "Kloth / agency", ""),
    ("Tue 1 - Wed 2 Dec", "Quick fixes to the current page: 'Enquire Now' button in the hero; one line of credentials; mention rPET round neck and polo tees.", "Kloth web", ""),
    ("Tue 1 - Wed 2 Dec", "Build both campaigns, ad groups, keywords, negatives, ads and assets from this file. Submit for review.", "Agency", ""),
    ("Thu 3 Dec", "Window 1 live. Check ads approved and spending by midday.", "Agency", ""),
    ("Mon 7 & Thu 10 Dec", "Search terms review: add negatives, note good terms.", "Agency", ""),
    ("Mon 14 Dec", "Window 1 ends (end date set). Brand stays on.", "Agency", ""),
    ("15 Dec - 2 Jan", "Review December. Build the Singapore landing page with the form on the page. Kloth sales tags each enquiry genuine / not genuine.", "Agency / Kloth", ""),
    ("Mon 4 Jan", "Window 2 live at S$56/day. Point ads to the new landing page if it's ready.", "Agency", ""),
    ("Thu 7, Mon 11, Thu 14 Jan", "Search terms review; pause keywords with 30+ clicks and no enquiry.", "Agency", ""),
    ("Fri 15 Jan", "Window 2 ends.", "Agency", ""),
    ("By Wed 20 Jan", "Decision meeting: use the S$240 reserve (extend to 29 Jan / after CNY) or hold. See plan section 8.", "Kloth + agency", ""),
]: ws.append(row)
finish(ws)

wb.save("Kloth-SG-Google-Ads-Build-Sheet.xlsx")
print("ok")
