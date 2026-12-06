# Day 55 Research C — Prescott, AZ — Verification Report
Date researched: 2026-11-27 (Arizona time)
Researcher: subagent, via browser.search / browser.open (official sites + reliable directories)
Inventory data as given in the task is quoted per business; conflicts are NOT summarized away.

---

## 1. Triton Eye Care — Prescott — vision / optometry

### Inventory data given
- Name: Triton Eye Care
- Address: 3155 Stillwater Dr, Prescott
- Phone: (928) 227-1738
- Category: vision / optometry

### Verified fields
- **Name:** Triton Eye Care — CONFIRMED. Official site footer: "© Triton Eye Care"
- **Street address:** 3155 Stillwater Dr Suite A, Prescott, AZ 86305
  - Official site (fetched 2026-11-27): "3155 Stillwater Dr Suite A | Prescott, AZ 86305" and "3155 Stillwater Dr Suite APrescott, AZ 86305"
  - CONFLICT / ADDITION vs inventory: inventory omits Suite A and ZIP 86305. Street, city match exactly.
- **Phone:** (928) 227-1738 — CONFIRMED, matches inventory exactly.
  - Official site: "P: (928) 227-1738"
  - Place/directory data: Phone: +19282271738
- **Website:** http://tritoneyecare.com/ (canonical https://www.tritoneyecare.com/)
  - LOADS / OFFICIAL: Yes. browser.open on 2026-11-27 returned the live homepage, crawled <1 minute before reading. Content is the practice's own: Dr. Gary Morgan, Prescott, cataracts/glaucoma/dry eyes etc.
  - Use this URL for the directory entry.
- **Category:** Optometrist / Eyecare Center — CONFIRMED. Place data: Primary Category: Optometrist; Secondary: Eyecare Center, Doctor.
- **Closed?** No. Place data: Operating Status: Active.

### Hours — MAJOR CONFLICT, DO NOT PUBLISH WITHOUT RESOLVING / NOTING
Two different schedules were found:

**A. Official website (tritoneyecare.com, fetched live 2026-11-27):**
> Hours: Mo,Tu,We,Th 08:30-17:00 Fr 08:30-12:30
- Mon 8:30 AM–5:00 PM
- Tue 8:30 AM–5:00 PM
- Wed 8:30 AM–5:00 PM
- Thu 8:30 AM–5:00 PM
- Fri 8:30 AM–12:30 PM
- Sat/Sun: not listed on official site (presumed closed)

**B. Google / place data attached to the same official listing:**
- Monday: 9:00 AM – 5:00 PM
- Tuesday: 9:00 AM – 5:00 PM
- Wednesday: 12:00 PM – 5:00 PM
- Thursday: 9:00 AM – 5:00 PM
- Friday: 9:00 AM – 4:00 PM

These conflict on every day, most sharply Wednesday (8:30 AM open per official site vs 12:00 PM open per place data) and Friday (12:30 PM close per official site vs 4:00 PM close per place data).
Recommendation: Use the official-site hours (A) as the directory source of record, and mark the entry "hours not confirmed" OR hold for a phone check, because the two sources cannot both be right. Do not silently merge them.

### Sources
- Official site homepage: http://tritoneyecare.com/ — opened 2026-11-27
- Official site services page: https://www.tritoneyecare.com/our-services/services-overview — footer repeats address/phone and Hours: Mo,Tu,We,Th 08:30-17:00 Fr 08:30-12:30
- Place data via search result 0 for "Triton Eye Care Prescott AZ 3155 Stillwater Dr" (tritoneyecare.com listing with place_id 384890123757737)

---

## 2. BACKUP 1: Mathis Eyecare LLC — Prescott — vision

### Inventory data given
- Name: Mathis Eyecare LLC
- Address: 3050 E State Route 69, Prescott
- Phone: NOT captured in inventory
- Category: vision

### Verified fields
- **Name:** Mathis Eyecare LLC — CONFIRMED in Optum directory (twice, same listing).
- **Street address:** 3050 E State Route 69, Prescott, AZ 86301 — CONFIRMED.
  - Optum: "3050 E State Route 69, Prescott, AZ 86301"
  - Optix-now directory independently lists "3050 E State Route 69, Prescott, AZ 86301" with the same phone (see below).
  - CONFLICT vs inventory: none on street/city; inventory omits ZIP 86301.
- **Phone: (928) 445-3933 — FOUND (was missing in inventory)**
  - Optum: "1-928-445-3933" for Mathis Eyecare LLC at this address.
  - Optix-now: "3050 E State Route 69, Prescott, AZ 86301, phone: +1 928-445-3933"
  - IMPORTANT CONTEXT / POSSIBLE CONFLICT: The same number is also listed by Optix-now as the Walmart Vision Center department number in Prescott: "For additional questions, call the vision center department at +1 928-445-3933." 3050 E State Route 69 is a Walmart address in Prescott, so Mathis Eyecare LLC appears to operate in / as the Walmart Vision Center optometry practice at that address. The number is corroborated for Mathis Eyecare, but a caller may reach it as "Walmart Vision Center." Note this in the entry note; do not present the number as a standalone private-practice line without that caveat.
- **Hours (Optum directory only — no official site to confirm against):**
  - Monday: 8:00 AM – 5:00 PM
  - Tuesday: 8:00 AM – 5:00 PM
  - Wednesday: 8:00 AM – 5:00 PM
  - Thursday: 8:00 AM – 5:00 PM
  - Friday: 8:00 AM – 5:00 PM
  - Saturday: Closed
  - Sunday: Closed
  - Optum caveat printed on the listing: "Hours may vary, please contact to schedule and confirm appointment availability."
  - Recommendation: publish with "hours not confirmed" note, or hold for phone check, since only one directory source carries them.
- **Provider named on listing:** Gregory Gerdes, OD — Optometrist, Accepting new patients (Optum). Note: a second Mathis Eyecare LLC listing exists in Cottonwood, AZ (2003 E Rodeo Dr, phone 1-928-634-4530, provider James Mathis, OD) — do NOT confuse the Cottonwood phone/address with the Prescott one.
- **Website:** NONE FOUND.
  - Multiple searches ("Mathis Eyecare LLC Prescott", "\"Mathis Eyecare\" Prescott website hours", "\"Mathis Eyecare\" 928-445-3933") returned no official business website — only the Optum facility directory page and aggregator listings (Optix-now, WebMD provider list). No URL should be invented for this entry; omit the website field or link the Optum directory only if the directory's format allows a directory link.
  - Optum listing URL: https://www.optum.com/en/care/facilities/az/arizona-advanced-surgery-12016_2060.html (page title in the index is misleading — "arizona-advanced-surgery" — but the page content fetched 2026-11-27 is Mathis Eyecare LLC at 3050 E State Route 69; a second Optum URL, .../mathis-eyecare-llc-12016_1721.html, is the Cottonwood location, not Prescott.)
- **Closed?** No evidence of closure. Optum lists it as a current facility with a provider accepting new patients. No "closed" / "permanently closed" marker found.

### Sources
- Optum facility page — opened 2026-11-27: https://www.optum.com/en/care/facilities/az/arizona-advanced-surgery-12016_2060.html
- Optix-now Prescott Valley / Prescott optometrist list: https://www.optix-now.com/ecp/best-eye-care/best-optometrists-prescott-valley-az
- Optix-now Walmart Vision Center Prescott page (same phone as vision-center department): https://www.optix-now.com/ecp/prescott/walmart-vision-center-1596

---

## 3. BACKUP 2: Miracle-Ear Hearing Aid Center – Prescott — hearing aids

### Inventory data given
- Name: Miracle-Ear Hearing Aid Center – Prescott
- Address: 1027 Fair St Ste C, Prescott
- Phone: (928) 366-5564
- Category: hearing aids

### Verified fields
- **Name:** Miracle-Ear Hearing Aid Center Prescott, AZ — CONFIRMED on official site.
- **Street address:** 1027 Fair St, Ste C, Prescott, AZ 86305 — CONFIRMED, matches inventory exactly (inventory omits ZIP 86305).
  - Official store page, fetched 2026-11-27: "1027 Fair St, Ste C, Prescott, AZ 86305" (repeated throughout page).
- **Hours — AGREE across sources:**
  - Monday: 8:00 AM – 4:30 PM
  - Tuesday: 8:00 AM – 4:30 PM
  - Wednesday: 8:00 AM – 4:30 PM
  - Thursday: 8:00 AM – 4:30 PM
  - Friday: 8:00 AM – 4:30 PM
  - Saturday: Closed
  - Sunday: Closed
  - Official site footer block: "Hours: Mo 08:00 AM-04:30 PM, Tu 08:00 AM-04:30 PM, We 08:00 AM-04:30 PM, Th 08:00 AM-04:30 PM, Fr 08:00 AM-04:30 PM" and search extract "Sa 00:00-00:00, Su 00:00-00:00". Place data gives the identical Mon–Fri 8:00 AM–4:30 PM schedule.
- **Website:** Official store page — LOADS / OFFICIAL: Yes.
  - https://www.miracle-ear.com/stores-near-me/hearing-aids-prescott-az/miracle-ear-hearing-aid-center-fair-st-s10437
  - browser.open on 2026-11-27 returned the full live store page (last update shown on page: 11/23/2026 in search extract). Staff named: Nicolas Mencarini, Hearing Aid Dispenser. Rating shown: 4.9/5 (70 reviews).
  - Use the clean store URL above without the ?mci= tracking parameter for the directory entry.
- **Category:** Hearing Aid Store — CONFIRMED. Place data: Primary Category: Hearing Aid Store; Secondary: Medical Supply Store, Medical Equipment Supplier, Medical Center.
- **Closed?** No. Place data: Operating Status: Active. Official page is actively booking hearing tests ("Limited booking availability for this store").

### Phone — MAJOR CONFLICT vs inventory, DO NOT PUBLISH INVENTORY NUMBER WITHOUT A PHONE CHECK
- **Inventory phone: (928) 366-5564**
  - This number IS supported by Google / place data attached to the official listing: "Phone: +19283665564" (place_id 4578088822293597, address 1027 Fair St Ste C, Prescott, AZ).
- **Official website phone: (928) 776-1065 — DIFFERENT**
  - The official Miracle-Ear store page fetched live on 2026-11-27 states, in its business block: "Phone: (928) 776-1065", "1027 Fair St, Ste C, Prescott, AZ 86305", and "Get directions (928) 776-1065". The same (928) 776-1065 appears in multiple crawls of the official page (last updates 11/22/2026 and 11/23/2026).
- So the two authoritative-looking sources disagree: official site = 776-1065, Google place listing = 366-5564 (= inventory). One may be a call-tracking / newer direct number, but that is not proven by any source found.
- Recommendation: HOLD this entry for a phone check, or publish (928) 776-1065 (official site) with a note that the Google listing shows (928) 366-5564. Do not publish the inventory number as verified — the business's own site contradicts it.

### Sources
- Official store page — opened 2026-11-27: https://www.miracle-ear.com/stores-near-me/hearing-aids-prescott-az/miracle-ear-hearing-aid-center-fair-st-s10437?mci=USDEMFQAUQDJA15M
- Place data via search result for "Miracle-Ear Hearing Aid Center Prescott AZ 1027 Fair St" (miracle-ear.com listing with place_id 4578088822293597, Phone: +19283665564)

---

## Summary of conflicts requiring parent decision
1. Triton Eye Care — hours conflict: official site Mon–Thu 8:30–5:00, Fri 8:30–12:30 vs Google Mon/Tue/Thu 9–5, Wed 12–5, Fri 9–4.
2. Miracle-Ear Prescott — phone conflict: official site (928) 776-1065 vs inventory/Google (928) 366-5564.
3. Mathis Eyecare — no official website exists/found; phone (928) 445-3933 is shared with / answered as Walmart Vision Center at the same address; hours from Optum only, with Optum's own "hours may vary" caveat.
