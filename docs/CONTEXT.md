# Brooks Team Orders: full context (for a Claude Project / future chats)

Owner: Henry Zhe-Heimerman (JHU athlete). Runs the team's Brooks wholesale shoe orders. Brooks contact at JHU: Bobby Van Allen (vanallen@jhu.edu), who sends the "Popular Shoes" PDF of wholesale prices. Henry wants direct, concise answers, no hedging. Venmo @hzhe1236. Phone (315) 484-0875. Henry's Gmail is where FastTrack (ordering), Billtrust (Brooks invoices/bills) and Venmo emails arrive.

## The system (built Nov 2026)
1. **Ordering site** (athlete-facing): https://hzhehe68.github.io/brooks-orders/
   - GitHub Pages, repo hzhehe68/brooks-orders (public). Source in /src: data.py (stock tables + PRICES), template.html (page), orders.gs (Apps Script). Build: `python3 data.py` writes stock.json; index.html = template.html with `__DATA__` replaced by stock.json (escape `<` as `<`). Push index.html to main; Pages redeploys in 1-2 min.
   - Tabs: Live stock (in-stock shoes/colors with sale discounts), Any other shoe (priced from the PDF list; shoes not on the PDF are priced by Henry by hand), Order status (reads the published CSV of Public Status; shows 10 rows at a time, searchable, includes all past orders).
   - Wholesale price = WSP x (1 - discount%). Shipping estimates on the site: AC $4/pair; home $8 for one pair, $4/pair for 2-5 in the same order. Henry reimburses/adjusts when the real invoice arrives. Site wording for AC: if 6+ pairs ship to AC in the same order, Henry reimburses $2.50 per pair (freight drops from $4 to $1.50).
   - "Any other shoe" price is shown big and confident, with a note near Place order that Henry will double check pricing and reach out if something changes.
   - Each shoe links to its public brooksrunning.com page for photos (no images are hosted). No Hopkins logo/marks (Henry's decision was to follow the style guide only for colors/fonts: Heritage Blue #002D72, Spirit Blue #68ACE5, Oswald + Work Sans).
   - Sale shoes appear in the stock tab only if actually in stock; Henry did not want all sale shoes in the Live stock tab, but wants the discount shown under shoes that are.
   - CFG in template.html: nextOrder / cutoff text, formAction, formFields, statusUrl. Update nextOrder and cutoff every cycle.
2. **Google Form** "Brooks Orders": responder https://docs.google.com/forms/d/e/1FAIpQLSeixTRxgnuzKrFfeDRTXWYjE7qyfNQunUzioPhkWcdx_KYeSQ/viewform. Fields: Name entry.1345386012, Order entry.360693563, Total entry.1986709014. The site POSTs to /formResponse through a hidden iframe. Google's reply can't be read, so the site always says "sent"; athletes confirm in Order status (1-2 min). Claude cannot edit Google Forms (no connector).
   - Order text format: `Brooks order for NAME` then lines `ITEM | shoe | M/W | size | width | color1 ; color2 ; ANY COLOR | $price | stock checked / NOT stock checked`, `SHIP | AC or address`, `SUB | yes/no`, `NOTES | ...`, `SHIPCOST | $x`, `TOTAL | $y`.
3. **Response sheet** "Untitled form (Responses)" id 11uc47hClv0wfvYLOTTj7gj6fXEvBLcVaPMLWxtsrQVU, tab "Form Responses 2" (linked). Bound Apps Script with an installable trigger (From spreadsheet, On form submit; it was once wrongly "On open"). It parses ITEM lines and appends one row per pair to Order Here (A-P) at the first empty row at or after row 18, Status "Submitted", Paid "No", with the full address and a per-pair share of shipping. Backup if the script ever fails: orders are still in the response sheet.
4. **Team workbook** (view-only, link-shared, team only) "Brooks Team Orders 2026-27": id 1LDJxifjKkzxuDQtr7fPu-IjSwqnBu71LtaZ3PK1DUm4. Link: https://docs.google.com/spreadsheets/d/1LDJxifjKkzxuDQtr7fPu-IjSwqnBu71LtaZ3PK1DUm4/
   - **Order Here**: header row 6, data from row 7. Columns A Name, B Shoe, C Size, D Color #1, E Color #2, F Color #3, G OK to substitute, H Ship to (full home address or AC; Henry OK'd showing addresses since the link is team only), I Date Ordered, J Color You Got, K Shoe Price, L Shipping, M Total Owed, N Athlete Paid (Yes/No), O Given, P Status. Statuses: Submitted -> Ordered -> Shipped -> Received (Received added Nov 30). Holds every past order since June 2026 (history imported from the original sheet).
   - **Invoicing**: athlete payment totals (formulas off Order Here), shipping rules, payments to Brooks, every Brooks invoice (51 invoices, $5,792.61 invoiced; payments total $4,583.20, remainder "Cleared" in the Brooks portal). No personal notes or confirmation numbers on this tab.
   - **Public Status**: formula in A2 filters Order Here rows 7-990 (extended Nov 30; originally capped at 216) to Athlete (first name + last initial), Shoe, Size, Color (J if set else D), Status (P), Ordered (I). Published to the web as CSV: https://docs.google.com/spreadsheets/d/e/2PACX-1vRw0Rlccs4uEfCeLlyHH_isT1xDFcgyyJWceqZxHTrGM0MMAPBFqtxtmVmh1kgGGYEY5M_gJANXupmQ/pub?gid=766721833&single=true&output=csv . The site reads this.
5. **Private notes sheet** (Henry only) id 1gNbThawBemQAqZ0nOKmFKEsqVz8M08OD31gH6VZGdcE, plus older dashboards "Brooks Order Dashboard (Nov 28, v2)" id 1wNVVP15zuczd93OP6LXLyEyhWvOf9UeBTia1BU6vCfg. The original order sheet (id 1R8tNUYqW6_wNFrkcAONVpPCRCIyoTl4xlGg5j6MjrCo, owned by Emmanuel, read-only to Claude) is the source of truth for history.
6. **Todoist** project "Brooks Team Orders" (id 6j69Q9MjxP5gFp8W) holds the recurring biweekly reminders below. Todoist quirk: after update-tasks/reschedule, recurring tasks can revert; delete and recreate with dueString "every other <day> starting <date> at <time>", then reschedule the first date if needed, and verify with find-tasks.

## Biweekly cycle (starting Dec 7, 2026; winter break may skip a cycle)
- **Mon**: Henry sends Claude FastTrack stock screenshots; Claude updates the site stock/sale prices. Henry then texts the team the heads-up with sale prices and the site link.
- **Fri 11:59pm**: orders close.
- **Sat**: Henry places the order in FastTrack (watch the $3,000 cap per order), pays the previous Billtrust bill, and sets statuses to Ordered in Order Here. (Brooks' 3-business-day guarantee used to be tied to ordering by 12pm ET Sunday; check whether Saturday ordering changes delivery timing.)
- **Mon after**: Henry tells Claude "brooks order update". Claude reads Gmail (FastTrack, Billtrust, Venmo) and updates the Invoicing tab (new invoices, payments to Brooks), Date Ordered/Status, and the Paid column.
- **During the week**: Henry tells Claude about AC pickups; Claude sets those rows to Received.
- **End of week (Fri)**: Henry texts athletes shipped to home addresses to confirm arrival, tells Claude who got theirs, and Claude marks Received.

## Rules and decisions (standing)
- **Freight (per pair)**: 1 pair in an order $8; 2-5 pairs $4 each; 6+ pairs $1.50 each. All AC pairs go in one order each cycle; each home address is its own order. Dropships are separate Brooks orders. Athlete share = order freight split across its pairs.
- **Venmo receipts override the Paid column.** Payments a couple of dollars short in the PAST count as paid (Adin Gillers -$2.00, Cedar Nichols-Barnhart -$2.00, Hadar Biger -$0.75, Alex Colletti 10/27 -$1.33, Ani Wedemeyer -$1.75; Emmanuel Leblond's $64 on 10/20 also counts). **In the future, tell Henry when an athlete pays short; do not silently accept.**
- Past orders: everything through 11/15/2026 is Received. 11/27 Henry's Ghost 18 GTX is Ordered.
- Do not hide home addresses. Athlete-facing pages should still use first name + last initial.
- Public Status/site must stay athlete-friendly and not long (10 rows shown, search for the rest).
- When a task is done, tell Henry briefly; flag anything that changes what he gets.

## Known data quirks (copied as-is from the original sheet)
- Odd/swapped prices on a few rows (Henry's Launch 12 $90.75 and Ghost Max 4 $66.00 on 8/22; Aakash's Ghost Max 4 $49.50 on 10/27). "Ghost Max 3" labels exist for older orders.
- Emmanuel Leblond 9/19 Launch 12 has no size and no address; Jack Maier 8/5 has no address.
- Carter Chui sent an unmatched $16.50 on 11/28. Tyson Bhalla/Nash Minor/Robert Van Allen/Jeremy Z-H Venmo items were personal, not Brooks.
- Only ~25 Venmo emails were reconciled (mostly Oct-Nov); June-Sept payments were left as paid.
- Pending in the Dec 12 order (Status Submitted, Paid No): Brady Ott (2x Launch 12, AC), Ia Reistad (Glycerin 23, Glycerin Max 2, home CO), Ava Pendley (Glycerin 23, AC). They were told not to resubmit.

## Wholesale PDF (Bobby Van Allen) as of Nov 30, 2026
Launch 12 $66 (25%), Glycerin Max 2 $110 (35%), Adrenaline GTS 25 $85.25 (35%), GTS 26 $85.25, Hyperion Max 3 $110 (35%), Hyperion Max 4 $110, Glycerin Max 3 $110, Glycerin 23 $96.25 (25%), Ghost 18 $82.50, Glycerin GTS 23 $99 (25%), Ghost Amp $82.50, Hyperion 3 $77 (35%), Ghost Trail $82.50 (25%), Hyperion Elite 6 $151.25, Elite 5 $151.25 (35%), Elite MD $99 (35%), Revel 9 $55, Glycerin Flex $93.50 (30%), Cascadia 19 $82.50 (35%), Cascadia 20 $88, Ghost Max 4 $90.75. Not on the PDF but ordered before: Ghost Max 3, Ghost 17, Ghost 18 GTX. Screenshots for Glycerin GTS 23, Ghost Amp, Hyperion Max 4, Glycerin Max 2, Hyperion 3 are not uploaded, so they stay under "Any other shoe" until there is demand.

## Tooling notes for Claude
- Sandbox shell and WebFetch cannot reach Google; the built-in browser (with request_access) can, and was used to read form entry IDs.
- Google Sheets tools: update_values parses like the UI; sheet ids: Order Here 1085277811, Invoicing 746353049, Public Status 766721833.
- Git commits: user.name "Henry Zhe-Heimerman", email noreply@users.noreply.github.com, plus the attribution lines the harness gives.
- Deleting a row in Order Here shifts rows; recompute row numbers (the script appends at the first empty row at or after row 18). Always re-read before writing statuses by row.
- Pushes: GitHub Pages can't be enabled through the API; already on.
