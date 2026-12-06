# Day 55 Research A — Prescott, AZ — Verification Report
Date checked: 2026-11-27 (Arizona time, America/Phoenix)
Researcher: subagent, web search + official-site fetch (browser.search / browser.open)
Inventory source checked: ~/workspace/gilded-pages/healthcare-inventory-draft.md lines 532-534
Progress source checked: ~/workspace/gilded-pages/healthcare-progress.md (Cottonwood CHCY entry, Day 53/54 notes)

Inventory data as given for this task (matches inventory draft):
- Mangum Dental — Prescott — 1229 Willow Creek Rd — (928) 778-4110 — dental. [NEW FIND 2026-11-09]
- Community Health Center of Yavapai – Prescott — Prescott — 1090 Commerce Dr — clinic (county FQHC) — (928) 583-1000. [NEW FIND 2026-11-09]
- Pro Solutions Dental Group — Prescott — 3192 Willow Creek Rd Ste C — dental — (928) 776-1208. [NEW FIND 2026-11-09]

---

## 1. Mangum Dental — Prescott

### Verified fields
- **Current name:** Mangum Dental — CONFIRMED. Official site title/header "Mangum Dental", "Prescott Dentist - Mangum Dental - Dr. Brett Mangum".
- **Street address:** 1229 Willow Creek Road, Prescott, AZ 86301 — CONFIRMED, matches inventory (inventory omitted ZIP; ZIP 86301 added from official site).
  - Official site footer, fetched 2026-11-27: "Mangum Dental / 1229 Willow Creek Road / Prescott, AZ 86301, Call Us Today, 928-778-4110, Email Us, info@mangumdental.com"
  - History page confirms relocation 2017-07-31 to this address from 1767 Willow Creek Road — so 1229 is the current, not former, location.
- **Phone:** (928) 778-4110 — CONFIRMED, matches inventory. Shown on official site homepage and every service page.
- **Website:** https://mangumdental.com/ (also listed as http://www.mangumdental.com/ in directory data)
  - Official: YES — it is the practice's own site, carrying its address, phone, email info@mangumdental.com, doctors and services.
  - Loads: YES — browser.open fetched https://mangumdental.com/ in full on 2026-11-27 (crawled <1 minute before fetch in the tool result). Search crawl was 1 day old / 23 hours for subpages.
- **Category:** Dental — CONFIRMED. Directory primary category "Dental Clinic / General Dentist, Dentist & Dental Office". Official site: family dental practice established in Prescott in 1978; Dr. J. Brett Mangum (owner since 2008), with Drs. James Ransdell / Richard Snow named in directory description (spelling varies: "Randell / Ransdell" in directory snippets — do not rely on directory spelling for doctor names).
- **Closed?** NO — Operating Status: Active in directory data; official site live and current. No closure notice found.
- **Hours:** **DIRECTORY-ONLY — NOT CONFIRMED ON OFFICIAL SITE.**
  - The official homepage as fetched on 2026-11-27 publishes NO hours in its text. No hours were found on the official pages fetched.
  - Directory (Google-derived place data returned by search) hours, timezone America/Phoenix:
    - Monday: 8:00 AM – 5:00 PM
    - Tuesday: 8:00 AM – 5:00 PM
    - Wednesday: 8:00 AM – 5:00 PM
    - Thursday: 8:00 AM – 5:00 PM
    - Friday: 8:00 AM – 2:00 PM
    - Saturday / Sunday: not listed (presumed closed — NOT explicitly stated in the source; do not state as verified)
  - This matches the task note "Hours were directory-only" and the Day 53 progress note: "Mangum Dental, Prescott (1229 Willow Creek Rd, (928) 778-4110, hours directory-only) — leads Day 54" / rolled to Day 55.
  - Recommendation for entry: use Mon–Thu 8 AM–5 PM, Fri 8 AM–2 PM with note "hours not confirmed" / directory-only, per rollout rule "Never invent… If a detail can't be verified, use the inventory's data and note 'hours not confirmed'".

### Conflicts vs inventory
- NONE on name, address, phone, or category.
- Only gap: ZIP (86301) not in inventory — add it. Hours remain unconfirmed by the official source, as already flagged in inventory/progress.

### Sources
- Official site homepage: https://mangumdental.com/ (fetched 2026-11-27)
- Official history page: https://mangumdental.com/history/
- Directory place data via search result 0 for "Mangum Dental Prescott 1229 Willow Creek Rd hours phone": http://www.mangumdental.com/ listing with hours above

---

## 2. Community Health Center of Yavapai – Prescott (CHCY Prescott)

### Verified fields
- **Current name:** Community Health Center of Yavapai (CHCY) — CONFIRMED. Official county page heading: "Community Health Center of Yavapai (CHCY), a division of Yavapai County Community Health Services (YCCHS)".
- **Street address:** 1090 Commerce Drive, Prescott, AZ 86305 — CONFIRMED, matches inventory (inventory omitted ZIP and used "Dr"; official uses "Drive"; ZIP 86305).
  - Official Locations section, fetched 2026-11-27: "Prescott / 1090 Commerce Drive / Prescott, AZ 86305 / Fax: (866) 323-8458"
  - CDC NPIN and CDC GetTested both list "1090 Commerce Dr, Prescott, AZ 86305".
- **Phone:** (928) 583-1000 — CONFIRMED for Prescott, matches inventory.
  - Official: "For more information… please call 928-583-1000 in the Prescott area or 928-639-8132 in the Verde Valley" and Contact Us: "Ash Fork/Prescott/Prescott Valley: (928) 583-1000; Cottonwood: (928) 639-8132".
  - CDC NPIN: Call Main Number +1 928-583-1000.
- **Website:** https://www.yavapaiaz.gov/Resident-Services/Health-Services/Community-Health-Center-of-Yavapai
  - Official: YES — Yavapai County government site (yavapaiaz.gov); there is no standalone CHCY domain. This is the correct official URL to use in the Gilded Pages entry (same URL pattern used for the already-published Cottonwood entry).
  - Loads: YES — browser.open fetched the full page on 2026-11-27 (crawled <1 minute before fetch).
- **Category / services:** County FQHC clinic — CONFIRMED.
  - Official page services: Primary Care, Dental Services, Family Planning/Reproductive Health, Pediatrics, Behavioral Health (in person and telehealth, age 6 through adulthood), Well Woman Health Check. Also: preventive screenings, chronic disease management, sliding fee scale, same-day and telehealth appointments, most insurances including AHCCCS and Medicare.
  - CDC NPIN classifies it "Federally Qualified Health Center (FQHC)". Task description "primary care/dental/behavioral" is accurate but incomplete — pediatrics and family planning are also official services.
  - Note on substance-use care: the Cottonwood inventory line claimed "substance-use care"; the Day-published Cottonwood entry in progress file correctly notes "Substance-use care NOT claimed (not named on the official page)". Same applies to Prescott — do NOT claim substance-use care for this entry.
- **Hours:** Monday – Friday 7:00 AM – 6:00 PM — CONFIRMED on official site, corroborated by CDC.
  - Official Hours section (fetched page): "Ash Fork: Fridays 8:00 AM - 4:30 PM / Monday - Friday 7:00 AM - 6:00 PM" — layout ambiguity: the 7 AM–6 PM Mon–Fri line follows the Ash Fork line without a location label in the extracted text. Read in context (Ash Fork is given its own Friday-only line as the exception), Mon–Fri 7–6 is the general CHCY hours for the other sites, including Prescott. This reading is corroborated independently below.
  - CDC NPIN for Prescott: Mon–Fri 7:00am–6:00pm. CDC NPIN for Cottonwood: same Mon–Fri 7–6.
  - Saturday / Sunday: Closed — stated in secondary listings (EasySTD) Mon–Fri 7–6, Sat/Sun Closed; official page lists no weekend hours.
- **Closed?** NO — active; official county page is current (carries 2025/2026 programme badges in fetched page), CDC listings current (crawled 1 day / 22 hours before check).

### Cottonwood distinction — CONFIRMED DISTINCT AND CURRENT
- Prescott location is a separate, distinct location from Cottonwood, listed side-by-side on the same official page:
  - **Prescott:** 1090 Commerce Drive, Prescott, AZ 86305 — phone (928) 583-1000 (Prescott-area number) — Fax (866) 323-8458
  - **Cottonwood:** 51 South Brian Mickelsen Parkway, Cottonwood, AZ 86326 — phone (928) 639-8132 (Verde Valley number) — Fax (866) 274-8919
  - Official spelling: "51 South Brian Mickelsen Parkway" — inventory task note said "51 Brian Mickelsen Pkwy"; published Cottonwood entry uses "51 S Brian Mickelsen Pkwy". Same place, no conflict in substance.
  - CDC NPIN has separate organisation pages: Prescott (…/community-health-center-yavapai) and Cottonwood Clinic (…/community-health-center-yavapai-2, 51 S Brian Mickelsen Pkwy, Cottonwood, AZ 86326, +1 928-639-8132, Mon–Fri 7–6).
  - Additional distinct CHCY sites on the official page (do not confuse with Prescott): Prescott Valley — 3212 North Windsong Drive Suite 200, Prescott Valley, AZ 86314, phone (928) 583-1000 (same Prescott-area phone, different address — already a separate inventory line); Ash Fork — 112 West Park Avenue, Ash Fork, AZ 86320, Fridays only 8:00 AM–4:30 PM.
  - CONFLICT IN OLDER SOURCE (flag, do not use): AZDHS sliding-fee PDFs (October 2019) list the Cottonwood site with phone (928) 583-1000 — that is the Prescott-area number applied across sites in that old table. The current official county page and CDC give Cottonwood its own number, (928) 639-8132. The published Cottonwood entry already handles this ("secondary … (928) 583-1000 conflicts noted"). For Prescott, (928) 583-1000 is correct in both old and current sources.

### Conflicts / secondary-source noise for Prescott (full, not summarised away)
1. **Testing-service hours vs clinic hours:** testing.com and CDC testing listings show Prescott testing hours Mon–Fri 7:00 AM–3:00 PM (testing.com, for the Prescott location). This is a testing-service subset listing, NOT the clinic's opening hours; it conflicts with the official/CDC-organisation Mon–Fri 7 AM–6 PM. Use 7 AM–6 PM for the directory entry; do not use 7–3.
2. **Email discrepancy:** CDC listings give web.chcy@yavapaiaz.gov; the official page as fetched 2026-11-27 gives Web.Health@yavapaiaz.gov under Contact Us. Email is not a Gilded Pages entry field — noted only for completeness; if ever used, prefer the official page's current address.
3. **Fax** is (866) 323-8458 for Prescott on the official page — not in inventory, not required, recorded here for completeness.

### Sources
- Official county page: https://www.yavapaiaz.gov/Resident-Services/Health-Services/Community-Health-Center-of-Yavapai (fetched 2026-11-27)
- CDC NPIN Prescott: https://npin.cdc.gov/organization/community-health-center-yavapai
- CDC NPIN Cottonwood: https://npin.cdc.gov/organization/community-health-center-yavapai-2
- CDC GetTested: https://gettested.cdc.gov/organizations/community-health-center-yavapai
- AZDHS sliding-fee PDFs (2019, older-source conflict above): https://www.azdhs.gov/documents/prevention/health-systems-development/sliding-fee-schedule/sliding-fee-primary-care-providers.pdf

---

## 3. Pro Solutions Dental Group — Prescott

### Verified fields
- **Current name:** Pro Solutions Dental Group — CONFIRMED. Official site header/footer: "Pro Solutions Dental Group". Full/former styling in directories: "Pro Solutions Dental Group: Offices of Jason C. Campbell, DDS" — same practice, not a different business.
- **Street address:** 3192 Willow Creek Road Suite C, Prescott, AZ 86301 — CONFIRMED, matches inventory ("3192 Willow Creek Rd Ste C"; official expands to "Road Suite C", ZIP 86301).
  - Official homepage footer, fetched 2026-11-27: "Business: Pro Solutions Dental Group / 3192 Willow Creek Road Suite C, Prescott, AZ 86301 / … Tel: 928-776-1208"
  - Official best-dentist page: "conveniently located at 3192 Willow Creek Road, Suite C, Prescott, AZ 86301"
  - Corroborating recent source: practice Instagram hiring post (2026-09-02 in search index) gives "3192 Willow Creek Rd suite C" and phone 928-776-1208 for @prescottdentist — recent activity at this address.
- **Phone:** (928) 776-1208 — CONFIRMED, matches inventory. Official homepage footer: "Phone: +1-928-776-1208".
- **Website:** https://www.prescottdentist.com/
  - Official: YES — practice's own site (dentists Dr. Jason Campbell, Dr. Rick Farnsworth, Dr. Mitchell Grimmer).
  - Loads: YES — browser.open fetched https://www.prescottdentist.com/ in full on 2026-11-27 (crawled <1 minute before fetch); multiple subpages crawled 1 day / 23 hours before check.
- **Category:** Dental — CONFIRMED. Directory: General Dentist / Dentist & Dental Office, Dental Clinic. Official: general, cosmetic, restorative and specialty dentistry; CEREC same-day crowns, implants, TMJ/TMD.
- **Closed?** NO — Operating Status: Active; official site current (team page notes staff joining in 2024 and 2025; search-indexed social post Sept 2026 hiring for this location).
- **Hours:** **CONFLICT — official site vs directory, Friday only (see below).**
  - **Official site (prescottdentist.com), repeated identically in the footer of the homepage and multiple service pages, fetched 2026-11-27:**
    - Mon, Tue, Wed, Thu: 08:00–17:00 (8 AM–5 PM)
    - **Fri: 08:00–14:00 (8 AM–2 PM)**
    - Sat/Sun: not listed
  - Directory (Google-derived place data): Mon–Fri 8:00 AM–5:00 PM, **including Friday 8–5**.
  - findglocal directory: Mon–Fri 08:00–17:00, also Friday 8–5.

### Conflicts vs inventory
- Name, address, phone, category: NO conflict with inventory.
- **FRIDAY HOURS CONFLICT (material):** Official site says Friday closes 2:00 PM; directories say Friday closes 5:00 PM. Per rollout source priority (official site first), use **Mon–Thu 8 AM–5 PM, Fri 8 AM–2 PM** and note the directory conflict in the entry, as prior batches have done for similar conflicts. Do NOT publish Friday 8–5 without noting the conflict.
- ZIP 86301 not in inventory — add it.

### Sources
- Official homepage: https://www.prescottdentist.com/ (fetched 2026-11-27)
- Official emergency page (same footer hours): https://www.prescottdentist.com/dental-care/emergency-dentistry/
- Official best-dentist page: https://www.prescottdentist.com/best-dentist-in-prescott-az/
- Directory place data via search result 2 for "Pro Solutions Dental Group Prescott 3192 Willow Creek Rd": https://www.prescottdentist.com/ listing with Fri 8–5 hours

---

## Summary table for entry building

| Business | Address (verified) | Phone | Hours to use | Website |
|---|---|---|---|---|
| Mangum Dental | 1229 Willow Creek Road, Prescott, AZ 86301 | (928) 778-4110 | Mon–Thu 8 AM–5 PM, Fri 8 AM–2 PM — DIRECTORY-ONLY, mark "hours not confirmed" | https://mangumdental.com/ |
| Community Health Center of Yavapai – Prescott | 1090 Commerce Drive, Prescott, AZ 86305 | (928) 583-1000 | Mon–Fri 7 AM–6 PM (official county + CDC) | https://www.yavapaiaz.gov/Resident-Services/Health-Services/Community-Health-Center-of-Yavapai |
| Pro Solutions Dental Group | 3192 Willow Creek Road Suite C, Prescott, AZ 86301 | (928) 776-1208 | Mon–Thu 8 AM–5 PM, Fri 8 AM–2 PM (official; directory Fri 8–5 conflict noted) | https://www.prescottdentist.com/ |

All three: open / active, none closed, all in Prescott, all match inventory on name, street address, and phone with no material conflict except the Pro Solutions Friday-hours conflict and the Mangum hours-confirmation gap detailed above.
