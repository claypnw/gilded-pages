# Gilded Pages Healthcare Rollout — Day 55 Research B
## Prescott, AZ — verification report

- Date checked: 2026-11-27 (America/Phoenix)
- Researcher task: verify, via official site or reliable directory, current name, street address, phone, hours, website URL (and whether it loads / is official), whether closed, and any conflicts vs the inventory data given.
- Method: web search + direct fetch (`browser.open`) of official / directory pages. No phone calls were made. Hours and other fields are reported exactly as the cited sources state them; where sources disagree, the disagreement is preserved, not resolved by guessing.
- Inventory data given for this batch is quoted at the head of each section.

---

## 1. True North Dentistry — Prescott

### Inventory data given
- Name: True North Dentistry
- Town: Prescott
- Address: 1959 Commerce Center Cir
- Phone: (928) 771-8166
- Category: dental

### Verified fields

| Field | Verified value |
|---|---|
| Name | True North Dentistry — matches inventory |
| Address | 1959 Commerce Center Cir, Prescott, AZ 86301 — matches inventory; ZIP 86301 was not in the inventory data and is added from the sources below |
| Phone | (928) 771-8166 — matches inventory, per the place listing tied to the official domain (see Sources) |
| Category | Dental Clinic / General Dentist / Cosmetic Dentist — matches inventory "dental" |
| Website | https://www.truenorthdentistry.com/ — official site; **loads** (fetched successfully 2026-11-27, page titled "Dentist in Flagstaff and Prescott, AZ \| True North Dentistry") |
| Closed? | No — place listing states "Operating Status: Active" |
| Hours | **Not confirmed — see Conflict 2.** Best-supported Prescott-specific statement: Mon–Thu 8:00 AM – 5:00 PM. Do NOT publish a Friday hour for Prescott without a phone check. Recommended directory wording: "Mon–Thu 8am–5pm; hours not confirmed" |

### Sources
1. Official site, fetched 2026-11-27: https://www.truenorthdentistry.com/
   - Confirms the practice name, Dr. Yang, and a full scope of preventive, restorative and cosmetic dentistry.
   - The fetched homepage text, however, lists **only the Flagstaff office**: "True North Dentistry - Flagstaff, 1251 W University Ave, Flagstaff, AZ 86001. (928) 214-0772" with "Hours: Mon, Tue, Wed, Thu: 08:00-17:00, Fri: 08:00-16:00".
2. Place listing surfaced under the official domain in search (truenorthdentistry.com):
   - "Address: 1959 Commerce Center Cir, Prescott, AZ, US"
   - "Operating Status: Active", "Primary Category: Dental Clinic"
   - "Phone: +19287718166"
   - "Website: https://www.truenorthdentistry.com/"
   - "Hours: Monday: 8:00 AM - 5:00 PM / Tuesday: 8:00 AM - 5:00 PM / Wednesday: 8:00 AM - 5:00 PM / Thursday: 8:00 AM - 5:00 PM" — no Friday, Saturday or Sunday hours listed.
3. WebMD provider listings (doctor.webmd.com), Prescott:
   - "True North Dentistry, 1959 Commerce Center Cir, Prescott, AZ, 86301" for Dr. David K Yang, DDS, and for Dr. Keith L Rosdahl, DDS, and Noelle Houck Mckenney at the same address.
4. Intake.Dental, Dentists in Prescott, Arizona (intake.dental, crawled ~3 hours before this check):
   - "Keith Rosdahl, D.D.S., P.C., General Practice Dentist, 1959 Commerce Center Cir. (928) 771-8166" — independently ties the inventory phone number to this street address.
5. Official site service pages (e.g. teeth cleaning page, truenorthdentistry.com, crawled 2 days before this check):
   - "Patients searching for a Flagstaff dentist or Prescott dentist can visit either of our offices…" — confirms a Prescott office exists in the practice's own wording, even though the fetched homepage footer gives only Flagstaff contact details.

### Conflicts and cautions — do not summarise away
1. **Official site does not publish the Prescott address, phone or hours in the fetched text.** Every official page fetched / surfaced carries the Flagstaff address (1251 W University Ave, Flagstaff, AZ 86001) and the Flagstaff phone (928) 214-0772. The Prescott address and the (928) 771-8166 phone rest on the place listing tied to the official domain, WebMD, and Intake.Dental — reliable directories, not on a Prescott location page on the official site itself. Using the Flagstaff phone (928) 214-0772 for the Prescott entry would be wrong for this listing.
2. **Prescott hours conflict between directory variants:**
   - Place listing (official-domain result): Mon–Thu 8:00 AM – 5:00 PM only; Fri/Sat/Sun not listed.
   - WebMD variant A: Mon–Thu 8:00 AM – 5:00 PM, Fri Closed, Sat Closed, Sun Closed.
   - WebMD variant B (a different provider profile for the same address): Mon–Wed 8:00 AM – 5:00 PM, Thu Closed, Fri Closed, Sat Closed, Sun Closed — i.e. Thursday is shown closed, contradicting variant A and the place listing.
   - The Mon–Fri 8–5 / Fri 8–4 hours seen on the official site and on PatientConnect365 / Birdeye are the **Flagstaff** office's hours and must not be copied onto the Prescott entry.
   - Net: Mon–Wed 8–5 is common to all Prescott sources; Thursday is disputed; Friday is either closed or unlisted in every Prescott-specific source. Hence "hours not confirmed" above.
3. **Phone / practitioner overlap at this address:** the same address and phone are also listed under individual practitioners at this location (notably Keith Rosdahl, D.D.S., P.C. on Intake.Dental, and Dr. David K Yang, DDS on WebMD). This is consistent with a multi-dentist practice operating as True North Dentistry; it is not evidence of a different business, but it means the (928) 771-8166 number may be answered under a practitioner's name.
4. No closure notice was found in any source checked.

---

## 2. Yavapai Advanced Vision Center — Prescott

### Inventory data given
- Name: Yavapai Advanced Vision Center
- Town: Prescott
- Address: 1727 Willow Creek Rd
- Phone: (928) 717-3259
- Category: vision / optometry

### Verified fields

| Field | Verified value |
|---|---|
| Name | Yavapai Advanced Vision Center — matches inventory |
| Address | 1727 Willow Creek Rd, Prescott, AZ 86301 — matches inventory; ZIP 86301 added from sources below |
| Phone | (928) 717-3259 — matches inventory, confirmed in two independent sources |
| Category | Optometrist / Eyecare Center — matches inventory "vision / optometry". Practice describes itself (via its Facebook page) as: Dr Stotler, functional / developmental / binocular optometrist; vision therapy and visual rehabilitation; evaluating and treating binocular vision disorders, learning difficulties, developmental delays, and brain injuries |
| Practitioner | Dr. Monica Rae Stotler, O.D. (WebMD styles her "Dr. Monica Rae Stotler, MD" — see Conflict 3) |
| Website | **No standalone official website was found.** The only website listed for this business in the place data is its Facebook page: https://www.facebook.com/Yavapai.Advanced.Vision.Center/ — use that as the website URL, or omit the website field; do not substitute any other eye practice's site (see Conflict 2) |
| Closed? | No — place listing states "Operating Status: Active" |
| Hours | **Low confidence — see Conflict 1.** Only source: Mon 12:00 PM – 6:00 PM; Tue–Fri 9:30 AM – 6:00 PM; Sat listed anomalously (see below); Sun not listed. Recommended directory wording: "hours not confirmed" |

### Sources
1. Place listing surfaced under facebook.com in search for "Yavapai Advanced Vision Center":
   - "Address: 1727 Willow Creek Rd, Prescott, AZ, US"
   - "Operating Status: Active", "Primary Category: Optometrist", "Secondary Categories: Eyecare Center"
   - "Phone: +19287173259"
   - "Website: https://www.facebook.com/Yavapai.Advanced.Vision.Center/"
   - Hours as in the table above.
   - Description quoted in the table above ("Dr Stotler. Functional / developmental / binocular Optometrist…").
2. TopNPI — Mrs./Ms. Monica Rae Stotler (topnpi.com, NPI-based, "Verified May 5, 2024" on the page):
   - "1727 WILLOW CREEK RD, Prescott, AZ 86301", "Phone (928) 717 3259"
   - "For questions specific to your health, contact Her office at (928) 717 3259."
   - Explicitly states: "Office hours are not verified and may vary. Call (928) 717 3259 to confirm."
3. WebMD, Best Optometrists in Prescott, AZ (doctor.webmd.com, crawled 12 days before this check):
   - "Dr. Monica Rae Stotler … Optometry, 1727 Willow Creek Rd, Prescott, AZ, 86301 … affiliated with Yavapai Regional Medical Center West."

### Conflicts and cautions — do not summarise away
1. **Hours rest on a single place/Facebook listing and are internally odd:** Monday opens at 12:00 PM while Tue–Fri open at 9:30 AM; Saturday is listed as "12:00 AM - 12:00 AM", which reads as a placeholder, not a real 24-hour day — do NOT publish Saturday as open 24 hours, and do not silently convert it to "closed" either; the honest state is unconfirmed. Sunday is not listed at all. TopNPI, the other source for this practice, expressly says its hours are not verified. A phone check is the only way to settle these hours.
2. **Name-collision risk — different "Yavapai" eye businesses:** searches also return Yavapai Eye Care LLC and Yavapai Eye Associates PC, at 7763 E Florentine Rd, **Prescott Valley**, AZ 86314 (phones 928-775-9393 / 801-645-4572, NPI records). Those are different businesses at a different address in a different town. Their names, phones, addresses and websites must not be merged into this entry. No source checked ties them to 1727 Willow Creek Rd or to Dr. Stotler.
3. **Practitioner credential styling differs by source:** TopNPI / NPI records style Dr. Stotler as O.D. (optometrist); WebMD's listing styles her "MD" while still classifying her under Optometry. The directory entry does not need her credential; if one is ever used, O.D. is the NPI-supported form.
4. **Shared / multi-tenant address:** 1727 Willow Creek Rd also appears for other, unrelated providers (e.g. a general dentist, Kevin Shuster, in Intake.Dental listings), and a commercial real-estate site (Realmo) surfaced a medical-office lease listing at "1727 Willow Creek Road, Prescott, AZ 86301". Neither establishes that Yavapai Advanced Vision Center has moved or closed — the place listing still states Active with the inventory phone — but both are reasons the entry's hours/address deserve a phone check before being treated as settled.
5. No closure notice was found in any source checked, and no official website other than the Facebook page was found despite searches on the exact business name, the practitioner's name, the address, and the phone number.

---

## 3. Williams Eye Care Group / LensCrafters — Prescott

### Inventory data given
- Name: Williams Eye Care Group / LensCrafters
- Town: Prescott
- Address: 3250 Gateway Blvd
- Phone: (928) 442-9202
- Category: vision (inside Prescott Gateway Mall LensCrafters?)

### Answer to the naming question — list this name
**List as: Williams Eye Care Group.**
It is the independent Doctor of Optometry practice located at / inside the LensCrafters store at that address (Suite 152). LensCrafters is a **separate, co-located retail business** with its own phone number and its own, longer store hours. Listing the entry as "LensCrafters", or using LensCrafters' phone or hours on the Williams entry, would be wrong. A directory note such as "Independent Doctor of Optometry at LensCrafters, Prescott Gateway Mall" is accurate and helpful.

### Verified fields — Williams Eye Care Group (the entry to publish)

| Field | Verified value |
|---|---|
| Name | Williams Eye Care Group — "Independent Doctor of Optometry" per its official LensCrafters eye-doctor page |
| Address | 3250 Gateway Blvd, Ste 152, Prescott, AZ 86303 — matches inventory; Suite 152 and ZIP 86303 added from the official page |
| Phone | (928) 442-9202 — matches inventory |
| Category | Vision / optometry — eye exams; eye exam starting fee $98.00 including dilation, contact lens starting fee $138.00 including fitting fee and eyeglass exam, per the official page |
| Website | https://local.lenscrafters.com/eyedoctors/az/prescott/3250-gateway-blvd.html?cid=yext_odLCOD1325-210000325 — the practice's official eye-doctor page on LensCrafters' local domain; **loads** (fetched successfully 2026-11-27, titled "Williams Eye Care Group \| Trusted Eye Doctors in Prescott, AZ") |
| Closed? | No — place listing states "Operating Status: Active"; the official page offers upcoming eye exam appointments |
| Hours | Mon–Sat 10:00 AM – 5:00 PM; Sun Closed |

### Verified fields — LensCrafters retail store (for contrast; NOT this entry)

| Field | Value |
|---|---|
| Name | LensCrafters |
| Address | 3250 Gateway Blvd, Ste 152, Prescott, AZ 86303-6857 (same street address and suite) |
| Phone | (928) 442-2428 — different from Williams Eye Care Group |
| Website | https://local.lenscrafters.com/us/az/prescott/3250-gateway-blvd.html?cid=yext_1325&y_source=1_MTIxMDc5Ny00MjAtbG9jYXRpb24ud2Vic2l0ZQ%3D%3D — loads (fetched successfully 2026-11-27) |
| Hours (store page as fetched) | Sun 11:00 AM – 6:00 PM; Mon–Wed 10:00 AM – 8:00 PM; Thu Closed; Fri 10:00 AM – 8:00 PM; Sat 10:00 AM – 7:00 PM — see Conflict 2 for a Thursday discrepancy in the place data |

### Sources
1. Official Williams Eye Care Group page, fetched 2026-11-27: https://local.lenscrafters.com/eyedoctors/az/prescott/3250-gateway-blvd.html?cid=yext_odLCOD1325-210000325&y_source=1_MjI4MDIxNC0xMDE1LWxvY2F0aW9uLndlYnNpdGU%3D
   - Headed "Williams Eye Care Group | Trusted Eye Doctors in Prescott, AZ" and labelled "Independent Doctor of Optometry".
   - "Williams Eye Care Group, 3250 Gateway Blvd, Prescott, AZ 86303. (928) 442-9202"
   - "Visit Us: 3250 Gateway Blvd Ste 152, Prescott, AZ (Arizona) 86303 … Phone: (928) 442-9202"
   - Hours: "Sunday Closed / Monday 10:00 AM - 5:00 PM / Tuesday 10:00 AM - 5:00 PM / Wednesday 10:00 AM - 5:00 PM / Thursday 10:00 AM - 5:00 PM / Friday 10:00 AM - 5:00 PM / Saturday 10:00 AM - 5:00 PM".
2. Place listing for Williams Eye Care Group (surfaced in search):
   - "Operating Status: Active", "Primary Category: Optometrist", "Phone: +19284429202", same Mon–Sat 10:00 AM – 5:00 PM hours, website = the eye-doctor page above.
3. CitySquares listing, Williams Eye Care Group, Prescott, AZ 86303 (citysquares.com, older crawl — 224 days before this check):
   - Corroborates Mon–Sat 10:00am to 5:00pm business hours and the same practice description.
4. Official LensCrafters store page, fetched 2026-11-27: https://local.lenscrafters.com/us/az/prescott/3250-gateway-blvd.html?cid=yext_1325&y_source=1_MTIxMDc5Ny00MjAtbG9jYXRpb24ud2Vic2l0ZQ%3D%3D
   - "LensCrafters, 3250 Gateway Blvd, Prescott, AZ 86303-6857. (928) 442-2428", "3250 Gateway Blvd Ste 152 … Phone: (928) 442-2428", store hours as in the contrast table.
   - Its FAQ confirms the model: a customer does "not need to have an exam with an Independent Doctor at a LensCrafters location in order to purchase glasses" — i.e. the eye doctor is independent of the store.
5. WebMD, Best Optometrists in Prescott, AZ (doctor.webmd.com):
   - "Kenneth Walter Williams, Optometry, 3250 GATEWAY BLVD STE 152, PRESCOTT, AZ, 86303" — the named optometrist at this suite, consistent with the "Williams" practice name.

### Conflicts and cautions — do not summarise away
1. **The inventory's combined name "Williams Eye Care Group / LensCrafters" conflates two businesses.** They share an address and suite, but have different names, different phones — Williams (928) 442-9202 vs LensCrafters (928) 442-2428 — and different hours — Williams Mon–Sat 10–5, Sun closed, vs the store's later evening / Sunday hours. Publish one entry, under Williams Eye Care Group, with Williams' phone and hours; optionally note the LensCrafters location in the entry's note field.
2. **LensCrafters store Thursday hours conflict within LensCrafters' own data:** the store page as fetched 2026-11-27 shows "Thursday Closed", while the LensCrafters place listing shows Thursday 10:00 AM – 8:00 PM. This affects only the retail store, not the Williams entry (Williams is open Thursday 10–5 in every source checked), but it is a further reason not to borrow store hours for the doctor entry.
3. **Mall name:** the official pages give the street address and Suite 152 but do not print the words "Prescott Gateway Mall" in the fetched text. 3250 Gateway Blvd is the mall's address as given in the task; the sources verify the street address and suite, not the mall name itself. Keeping "(Prescott Gateway Mall)" / "at LensCrafters" as a location note is consistent with all sources, but it is not independently confirmed by the fetched official text.
4. ZIP differs in form by business: Williams pages use 86303; the LensCrafters store page uses 86303-6857. Use plain 86303 for the Williams entry.
5. No closure notice was found for either business; both place listings state Active.

---

## Summary of inventory-vs-verified outcome

| # | Business | Inventory match? | Key issue for the batch |
|---|---|---|---|
| 1 | True North Dentistry | Name, address, phone, category all match | Prescott hours conflict (Thu disputed, Fri closed/unlisted); official site lists only Flagstaff contact details — use "hours not confirmed" |
| 2 | Yavapai Advanced Vision Center | Name, address, phone, category all match | No standalone website (Facebook page only); hours single-sourced and anomalous on Sat — use "hours not confirmed"; do not confuse with Prescott Valley "Yavapai Eye" businesses |
| 3 | Williams Eye Care Group | Name (in part), address, phone, category match | List as Williams Eye Care Group only — independent optometrist at LensCrafters, Ste 152; never use LensCrafters' phone (928) 442-2428 or store hours |

All three businesses are listed as Active / not closed in the sources checked on 2026-11-27.
