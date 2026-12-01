from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from content import *

MAG = RGBColor(0xA0, 0x22, 0x6E)
doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.2); s.top_margin = s.bottom_margin = Cm(2)
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)
for lvl, size in ((1, 15), (2, 12)):
    h = doc.styles[f"Heading {lvl}"]; h.font.color.rgb = MAG; h.font.size = Pt(size); h.font.name = "Calibri"

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcolor); tcPr.append(sh)

def table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers)); t.style = "Table Grid"
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ""; r = c.paragraphs[0].add_run(h); r.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255); shade(c, "A0226E")
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
            if str(v).startswith("Total") or str(v).startswith("**"):
                cells[i].text = str(v).strip("*"); cells[i].paragraphs[0].runs[0].bold = True
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs: r.font.size = Pt(9.5)
    if widths:
        t.autofit = False
        grid = t._tbl.tblGrid
        for i, gc in enumerate(grid.findall(qn("w:gridCol"))): gc.set(qn("w:w"), str(int(widths[i] * 567)))
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Cm(w)
    doc.add_paragraph()

def P(text, bold_lead=None):
    p = doc.add_paragraph()
    if bold_lead: p.add_run(bold_lead).bold = True
    p.add_run(text); return p

def B(text, bold_lead=None):
    p = doc.add_paragraph(style="List Bullet")
    if bold_lead: p.add_run(bold_lead).bold = True
    p.add_run(text); return p

def H(t, l=1): doc.add_heading(t, l)

# ---------------- Title
t = doc.add_paragraph(); r = t.add_run("Kloth Singapore: Google Ads Test Plan"); r.bold = True; r.font.size = Pt(20); r.font.color.rgb = MAG
doc.add_paragraph("Search campaigns for sustainable corporate merchandise and apparel  |  Kloth Singapore Pte. Ltd.  |  Prepared 1 December 2026")
P("Kloth-SG-Google-Ads-Build-Sheet.xlsx (keywords, negatives, ad copy, assets, budget and timeline, ready to build from).", "Companion file: ")

# ---------------- 1 Summary
H("1. Summary")
table(["Item", "Plan"], [
    ("Market", "Singapore only. English. Search ads only."),
    ("Account", "Existing Google Ads account (Kloth Malaysia Sdn. Bhd.), billed in MYR."),
    ("Campaigns", "2: Brand (S$3/day) and Sustainable Merch & Apparel (S$37–53/day, 6 ad groups)."),
    ("Test windows", "Window 1: Thu 3 – Mon 14 Dec 2026.  Window 2: Mon 4 – Fri 15 Jan 2027.  Weekdays, 8am–7pm."),
    ("Budget", "S$1,120 in total (the same as 2 × 14 days × S$40): S$320 in December, S$560 in January, S$240 held in reserve. About RM3,580 at RM3.20 per S$."),
    ("Goal", "Website enquiry form submissions. WhatsApp clicks tracked as a secondary signal."),
    ("Realistic outcome", "About 150–350 clicks and 5–17 enquiries across both windows. Enough to learn which searches work, but probably short of the 15 enquiries needed to judge cost per enquiry."),
    ("Biggest risk", "The landing page. The current page has no form, its only call-to-action is two-thirds of the way down, and it doesn't name the certifications. See section 6."),
], [4, 12.5])

# ---------------- 2 Answers
H("2. Answers to your questions")
H("Account under Kloth Malaysia: is it an issue?", 2)
P("No, it isn't a blocker. A Malaysian account can target Singapore, and it's the simplest way to keep MYR billing. Three things to know:")
B(" Google shows the verified advertiser (Kloth Malaysia Sdn. Bhd.) in the 'About this advertiser' panel. Few buyers look, and the Kloth brand is the same.", "Advertiser name.")
B(" Google's invoices will be in Kloth Malaysia's name. If Kloth Singapore needs the cost on its own books, handle that with an intercompany recharge. A separate account in Kloth Singapore's name would likely bill in SGD, which conflicts with the MYR requirement. Check with your accountant.", "Invoices.")
B(" Name every campaign with 'SG |' so Singapore results stay separate from any Malaysian campaigns. The enquiry form conversion can be shared, because Google credits conversions to the campaign that got the click.", "Reporting.")
P("Two settings matter most: location option 'Presence: people in or regularly in Singapore' (not the default, which also reaches people in Malaysia searching about Singapore), and budgets entered in RM.")

H("Is the current page suitable as the landing page?", 2)
P("It's usable for the December window with two small fixes, but a dedicated Singapore page should be ready for January. Section 6 explains why.")

H("WhatsApp or website form?", 2)
P("Keep the website form as the goal, as you planned. It gives cleaner tracking, captures company details and creates a record sales can qualify. But don't hide WhatsApp: many Singapore B2B buyers prefer it, so a buyer who can't find it may leave. Recommendation:")
B("Put a Singapore WhatsApp button on the landing page as a secondary option, under the form.")
B("Track WhatsApp clicks as a secondary conversion in Google Ads. It will be reported but won't steer bids.")
B("Don't add a call or WhatsApp asset to the ads at launch. That would send clicks away from the form.")
B("Ask sales to note 'found us on Google' for WhatsApp enquiries, so they can be counted in the review.")

H("Responsible Recycling Mark wording", 2)
P("Neither option as written. 'TÜV SÜD RRM Gold' relies on an acronym buyers won't recognise. 'Gold, Responsible Recycling Mark' is 31 characters, one over the headline limit, and it drops TÜV SÜD, whose name is what makes the claim credible. Recommended:")
B(" RRM Gold Rating by TÜV SÜD  (26 characters)", "Headline:")
B(" Scored Gold in the Responsible Recycling Mark (RRM) by TÜV SÜD.", "Description:")
B(" RRM Gold supports Singapore's CORA assessment of recycling in the Closed-Loop network.", "Singapore angle (description):")
P("Naming the certifier is different from naming a client, so it doesn't conflict with your 'no specific brands' rule. Please check TÜV SÜD's usage guidelines for the mark before launch. Certifiers often specify approved wording. If it has to be dropped, the fallback headline is 'Gold-Rated Recycling Process'.")

H("Plastic bottle figures", 2)
P("The linked page gives one per-item figure: 'each uniform shirt is made using 19 recycled plastic bottles', plus 500,900+ bottles recycled overall (as at June 2026). It gives no separate figures for the round neck or polo t-shirts (they may be in images the page check couldn't read). So the ads use '19 bottles' only in the context of uniforms, and 'made from recycled plastic bottles' for tees and polos. If you send per-item figures, I'll add them.")

H("No client names", 2)
P("OCBC isn't named anywhere in the ads. Social proof uses '43+ corporate clients' (from the site's impact data) instead.")

# ---------------- 3 Budget
H("3. Budget and timing")
P("Your point about December is the key constraint. Buyers wind down from mid-December, and the 3–14 December window is shorter than planned because setup and ad review take 1–2 days. So the recommendation keeps your total investment the same but puts more of it into January, which is the main CNY ordering period (CNY is Sat 6 Feb 2027).")
table(["Window", "Dates", "Days live", "S$/day", "Max spend", "≈ RM", "Expected enquiries"], [
    ("1: December", "Thu 3 – Mon 14 Dec", "8 weekdays", "40 (3 brand + 37)", "S$320", "RM1,024", "2–6"),
    ("2: January", "Mon 4 – Fri 15 Jan", "10 weekdays", "56 (3 brand + 53)", "S$560", "RM1,792", "3–11"),
    ("Reserve", "Decide by 20 Jan", "—", "—", "S$240", "RM768", "1–5 if used"),
    ("Total", "", "18 days", "", "S$1,120", "RM3,584", "5–17 (+ reserve)"),
], [2.6, 3.2, 2.1, 2.9, 1.9, 1.9, 2.6])
B(" Each window is 14 calendar days × S$40 = S$560. December uses only S$320 of that because it's 8 working days. Moving the unused S$240 to the reserve keeps your total investment the same, so you can still back January if it works.", "Why S$56/day in January?")
B(" Weekdays 8am–7pm only. Corporate buyers search during work hours, and weekend clicks on B2B terms in Singapore tend to come from consumers.", "Why weekdays only?")
B(" Use the S$240 to extend January (18–29 Jan), only if January is producing enquiries and Kloth can still deliver before CNY. Otherwise hold it for a post-CNY window from 15 Feb, when new-year budgets open.", "Reserve.")
B(" Run both windows at S$40/day: S$720 maximum, no reserve. This is in the spreadsheet's Budget tab.", "If S$40/day must stay a hard cap:")
B(" Keep it running between windows. It only costs money when someone searches 'Kloth', which is likely to be a few dollars a month. It stops a competitor taking those searches during the CNY period.", "Brand campaign:")
P("Notes. (1) Google can spend up to 2× the daily budget on a busy day, so set end dates and check spend daily. (2) Singapore's eco-specific searches are low-volume, so the campaign may not spend its full budget. That's normal: it means search volume is the limit, not money. (3) Exchange rate assumed at RM3.20 per S$ (live quotes vary between about 3.1 and 3.5). Update the yellow cell in the spreadsheet on launch day and enter budgets in RM.")

# ---------------- 4 Structure
H("4. Campaign structure")
P("With S$37–53/day, the consultant's five separate campaigns would each get too little budget to learn from. Instead, one non-brand campaign holds six ad groups that share a budget. Spend moves to whichever groups get searches, and each still has its own keywords, bids and ads.")
rows = []
for camp, ag, cpc, status, kws in AD_GROUPS:
    rows.append((camp.replace("SG | ", ""), ag, len(kws), f"S${cpc:.2f}", ", ".join(kws[:4]) + ("…" if len(kws) > 4 else "")))
table(["Campaign", "Ad group", "Kws", "Max CPC", "Examples"], rows, [3.2, 3.8, 1.2, 1.6, 7.2])
B(" Phrase and exact match only, with Manual CPC. Broad match and smart bidding come later, once there are 15–30 tracked enquiries.", "Match types and bidding:")
B(" All 'Malaysia' variants, the Malay-language keywords and the Hari Raya terms are removed. Singapore variants are added (e.g. 'eco friendly corporate gifts singapore'), plus rPET round neck and polo t-shirt terms.", "Adjusted for Singapore:")
B(" Plain 'corporate gifts singapore' is left out. It's expensive (S$5–10 a click) and full of price-driven buyers.", "Generic terms:")
B(" The Christmas ad group is built but paused. Enable it only if Kloth can deliver Christmas orders placed after 3 December (see open item on lead times).", "Christmas:")
B(" 58 negative keywords from day one, in 10 themes, including weddings and birthdays, since 'door gifts' searches in Singapore are often for weddings. Full list in the spreadsheet.", "Negatives:")

# ---------------- 5 Ads
H("5. Ads and approved claims")
P("Each ad group gets a responsive search ad. The two core groups (merchandise and gifts) get two ads each to test two angles: A, the recycled-bottle story, and B, credentials. Every headline and description has been checked against Google's limits (30 and 90 characters). The full copy is in the 'Ads (RSA)' tab.")
table(["Claim", "How it appears in ads"], [
    ("APEC award", "Headline: 2026 APEC BCG Award Winner  |  Description: One of three winners of the 2026 APEC Bio-Circular-Green (BCG) Award."),
    ("TÜV SÜD RRM", "Headline: RRM Gold Rating by TÜV SÜD  |  Description: Scored Gold in the Responsible Recycling Mark (RRM) by TÜV SÜD."),
    ("CORA / CLPN", "Description: RRM Gold supports Singapore's CORA assessment of recycling in the Closed-Loop network."),
    ("MDBC MISA 2023", "Headline: MISA Awards 2023 Winner (credentials ads). The full award name goes on the landing page; it means less to Singapore buyers."),
    ("GRS", "Headline: GRS Certificate on Request  |  Callout: GRS Cert on Request"),
    ("Recycled bottles", "500,900+ Bottles Recycled; 19 bottles per uniform shirt (uniform ads only)"),
    ("Social proof", "43+ Corporate Clients (no client names)"),
    ("Products", "rPET round neck tees, polo shirts, uniforms, lanyards, tote bags, caps, scarves"),
], [3.5, 13])
P("Assets: 8 callouts, a 'Types' structured snippet (products) and 4 sitelinks. Sitelinks must each point to a different page. Two are ready (/contact and the sustainable merchandise page), and two need the new Singapore page or an impact/awards page.")

# ---------------- 6 Landing page
H("6. Landing page")
P("Findings on klothcircularity.com/sustainablemerchandiseandapparel:")
for x in [
    "No form on the page. The 'Enquire Now' button leads to /contact, so every enquiry takes an extra click, and some people drop off at each step.",
    "The only call-to-action is about two-thirds of the way down. Mobile visitors may never reach it.",
    "None of the certifications or awards in the ads appear on the page. It only says 'international certifications'. Buyers who click on an award message should see it confirmed.",
    "Round neck and polo t-shirts aren't mentioned; products are described only generally.",
    "The only address is in Kuala Lumpur, and there's no Singapore contact. That weakens trust for Singapore buyers.",
    "Some distractions: shop, log-in and social links.",
]: B(x)
P("For December (by 2 Dec, if possible): ", None).runs[0].bold = True
B("Add an 'Enquire Now' button at the top, beside the hero image.")
B("Add one line of credentials near the top: 2026 APEC BCG Award · RRM Gold by TÜV SÜD · MISA Awards 2023 · GRS certificate on request.")
B("Mention rPET round neck and polo t-shirts in the apparel section.")
P("If these can't be done in time, still launch. December is mainly a data window.")
P("For January: a dedicated Singapore page (e.g. /sg-sustainable-merchandise) containing:", None).runs[0].bold = True
for x in [
    "A headline that matches the ads ('Sustainable Corporate Merchandise & Apparel for Singapore'), and the enquiry form at the top of the page.",
    "Form fields: name, company, work email, phone (+65), products of interest, approximate quantity, date needed, message. Keep it to 6–8 fields.",
    "A trust strip with the four credentials, plus GRS available on request.",
    "Product grid: rPET round neck tees, polos, uniforms, lanyards, totes, caps, scarves, with bottles-per-item figures where available.",
    "How it works (brief → sample → production → delivery to Singapore), with typical lead times and minimum order quantities.",
    "Impact figures and the case study (the site can name clients; the ads don't).",
    "A short FAQ: minimum order, lead time, delivery to Singapore, invoicing currency.",
    "Singapore WhatsApp button (secondary) and Kloth Singapore Pte. Ltd. in the footer.",
    "After submitting, send people to a /thank-you page. This is the most reliable way to track Wix forms as conversions.",
]: B(x)

# ---------------- 7 Tracking
H("7. Conversion tracking (before launch)")
P("Having the Google tag installed isn't enough on its own. It also needs a conversion action that fires when the form is submitted. Checklist:")
for x in [
    "In Goals → Conversions, confirm a 'Contact form submission' action exists, is set as Primary, and counts 'One' per click.",
    "Submit a test enquiry and confirm it registers (Tag Assistant, or the conversion status turning 'Recording').",
    "Add 'WhatsApp click' as a Secondary conversion action, once the button is on the page.",
    "Make sure auto-tagging is on and GA4 is linked.",
    "Sales keeps a simple log of each enquiry from Google: date, company, product, quantity, and whether it's a genuine buyer.",
]: B(x)

# ---------------- 8 Management & decisions
H("8. Management routine and decision rules")
table(["When", "What"], [
    ("Twice a week during windows", "Review search terms and add negatives; check spend, cost per click and the first enquiries."),
    ("Between windows (15 Dec – 2 Jan)", "Review December results; build the landing page; get sales' verdict on each December enquiry."),
    ("During January", "Pause keywords with 30+ clicks and no enquiry. Shift bids toward ad groups producing enquiries."),
    ("By Wed 20 Jan", "Decision meeting, using the rules below."),
], [5, 11.5])
P("Two short windows probably won't produce the 15 enquiries needed to measure a reliable cost per enquiry. So the decision on 20 January uses early signs as well as enquiry numbers:")
table(["If, across both windows…", "Then"], [
    ("5+ enquiries, and at least 2 confirmed as genuine buyers", "Keep going: run always-on from February at S$40/day until there are 15 enquiries, then judge cost per enquiry against the S$120–300 range."),
    ("Some enquiries but poor quality", "Tighten keywords and negatives and require company details on the form, then run one more 2-week window."),
    ("150+ clicks and no enquiries", "The problem is likely the landing page or offer, not the keywords. Fix the page before spending more."),
    ("Few clicks (budget not spent)", "Search volume is the limit. Add the generic 'corporate gifts singapore' terms in a separate, tightly capped campaign."),
], [6.5, 10])
P("Once there are 15 enquiries, your original rule applies: if cost per enquiry is S$120–300 and sales confirms the leads are genuine buyers, expand budget, keywords and markets. If not, pause and adjust. When scaling, increase budgets by about 20% every 1–2 weeks rather than in large jumps.")

# ---------------- 9 Open items
H("9. Open items")
table(["Item", "Needed for", "Owner"], [
    ("Products, minimum order quantities and lead times for Singapore orders (your Q10)", "Christmas ad group; CNY messaging; reserve decision; landing page FAQ", "Kloth"),
    ("Bottles per item for rPET round neck and polo t-shirts", "Ad copy and landing page", "Kloth"),
    ("TÜV SÜD guidance on wording for the Responsible Recycling Mark", "Before launch", "Kloth"),
    ("Confirm the enquiry-form conversion action records a test submission", "Before launch (2 Dec)", "Kloth / agency"),
    ("Quick fixes to the current page", "December window", "Kloth web"),
    ("Dedicated Singapore landing page with form and /thank-you page", "January window", "Kloth web"),
    ("Exchange rate on launch day", "Entering budgets in RM", "Agency"),
], [8, 6, 2.5])

doc.save("Kloth-SG-Google-Ads-Plan.docx")
print("ok")
