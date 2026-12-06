# Day 64 — Research H: Substitute candidates (Prescott Valley, 2026-11-15 finds, in inventory order)

Date of research: 2026-12-05 (Arizona time)
Method: public web only — browser.search / browser.open. No live browser tasks, no phone calls.
Standing rule applied: a single aggregator / place listing alone is NOT enough to publish — that is a HOLD for a phone check.

Verdicts at a glance:
1. Lyon Orthodontics Lab — **HELD** (single-source only; no website, no hours; likely B2B lab — phone check must settle patient-facing vs dentists-only, and if dentists-only it closes as SKIPPED, Aqualizer precedent)
2. Southwest Kidney Institute – Prescott Valley — **PUBLISHABLE**
3. Genoa Healthcare – Prescott Valley — **HELD** (phone-number conflict between the two sources that exist)

---

## 1. Lyon Orthodontics Lab — HELD (strong skip lean)

Inventory entry: 3550 N Mountain View Dr, Prescott Valley, dental lab, (928) 772-9314.

### What was found, per fact

- **Name / address / phone — ONE source only.** The Meta AI place listing (place_id 1389597718255893, surfaced under meta.ai in search results) gives: "Address: 3550 N Mountain View Dr, Prescott Valley, AZ, US", "Operating Status: Active", "Primary Category: Dental Clinic", "Phone: +19287729314". That matches the inventory address and phone exactly — but the inventory itself most likely came from this same listing, so this is not independent corroboration.
- **Second mention is a derivative aggregator, with no hard facts.** DentistsRanked (dentistsranked.com, "Best Cosmetic Dentists / Invisalign / Dental Bonding in Prescott Valley, AZ (2026)") lists "Lyon Orthodontics Lab" at rank #24, score 11/100, "Google ratings are not yet collected", with a generic service list (general dentistry, cleaning, emergency care, root canal, extraction, wisdom teeth, implants, Invisalign "+9 more"). Its Lyon snippet gives **no address, no phone, no hours, and no website**. The generic patient-service list also conflicts with the name "Lab" (see below) and reads as boilerplate applied to all 44 clinics in its list, not as checked facts about this business.
- **Phone search found nothing else.** A search for the exact number "928-772-9314" / "772-9314" returned no listing for this business at all (only an unrelated nearby dental place listing).
- **No official website.** No website for Lyon Orthodontics Lab was found in any search. Nothing to verify loading.
- **No hours.** No source gives hours for this business.
- **The street address looks residential.** CountyOffice property records for N Mountain View Dr, Prescott Valley list "3550 N Mountain View Dr, Prescott Valley, AZ 86314" as a property valued at $480,525, built 1999; neighbouring numbers on the same street (3250, 3600 N Mountain View Dr) appear in Zillow / real-estate listings as single-family houses (3 beds / 2 baths). No commercial or dental listing attaches to the address itself. This does not prove the lab is not there — a small lab can run from a house — but it adds to the unverified picture.
- **Customer type (the B2B question) — no direct source.** No web source describes who Lyon Orthodontics Lab's customers are. The evidence is indirect only:
  - The name itself says "Orthodontics Lab" — a laboratory, i.e. a business that makes orthodontic appliances for dental practices, not a clinic that treats walk-in patients.
  - The one place listing contradicts the name, calling it "Dental Clinic / Dentist & Dental Office" (Meta AI place listing).
  - DentistsRanked contradicts the name the other way in effect, listing patient services (cleanings, root canals, extractions) that a lab does not perform on patients.
  - These two aggregator characterisations cannot both be right, and neither is an official source.

### Verdict: HELD — do not publish
- Reasons: (1) address + phone rest on a **single place listing** — under the standing pattern that alone is a hold for a phone check; (2) no official website; (3) no hours from any source; (4) conflicting category claims (lab vs dental clinic vs full patient dentistry) with no official source to settle them; (5) address appears in property records as a house.
- **Phone check must ask:** (a) is the lab still operating at 3550 N Mountain View Dr? (b) does it take patients directly, or does it make appliances only for dentists / orthodontists?
- **If the phone check confirms dentists-only (B2B): close as SKIPPED**, on the Day 63 Aqualizer precedent — a trade-only lab is not a patient-facing directory entry. The name makes this the probable outcome; the web record alone does not prove it, so it is held, not skipped outright, today.

---

## 2. Southwest Kidney Institute – Prescott Valley — PUBLISHABLE

Inventory entry: 3100 Navajo Dr, Suite B2, Prescott Valley, nephrology, (480) 610-6100.

### What was found, per fact

- **Official website — verified, loads.** The official location page https://swkidney.com/locations/prescott-valley-az/ was opened and read in full (crawled 2026-12-05). The site's main domain is swkidney.com (Southwest Kidney Institute).
- **Address — confirmed, two sources.** Official location page (swkidney.com): "3100 Navajo Dr, Suite B2, Prescott Valley, AZ 86314" (stated twice on the page). Optum facility listing (optum.com, search result for this facility): "3100 N Navajo Dr Ste B2, Prescott Valley, AZ 86314". Difference is only the "N" directional in Optum; street number, suite and ZIP agree. Use the official form: **3100 Navajo Dr, Suite B2, Prescott Valley, AZ 86314**.
- **Phone — confirmed, two sources.** Official location page: "480-610-6100". Optum listing: "1-480-610-6100". Matches inventory. (Official fax, for the record: 928-227-2422, swkidney.com.)
- **Hours — Mon–Fri 8:00 AM–5:00 PM, Sat/Sun closed.** The official Prescott Valley page itself does not print hours. Hours come from the Optum facility listing for this exact address: Monday–Friday 8:00 AM–5:00 PM, Saturday closed, Sunday closed, with the note "Hours may vary, please contact to schedule and confirm appointment availability." This is consistent with the official site's own Prescott location page (swkidney.com/locations/prescott-az/), which prints "Hours of Operation: Monday – Friday: 8 a.m. – 5 p.m." for the sister office. Hours are therefore publishable as Mon–Fri 8–5, sourced to Optum + the official site's pattern for its offices; they are not printed on the Prescott Valley page itself — noted here so the entry does not overstate the source.
- **Currently open — yes.** The official location page is live with a "Schedule Now" action (swkidney.com). Optum lists a provider at this facility (Jeffrey Beaird, PA) as "Accepting new patients" (optum.com search result).
- **Services — from the official page (swkidney.com).** Nephrology care: diagnosis and treatment of chronic kidney disease, acute kidney injury, hypertension, diabetic kidney disease, kidney stones, proteinuria, hematuria, electrolyte imbalances, CKD-Mineral & Bone Disorder, and anemia related to kidney disease; kidney function testing; dialysis management and oversight (treatment provided at a dialysis center); kidney transplant preparation support.
- **Minor note, not a hold reason.** An NPPES NPI Registry record surfaced in search lists a secondary address "3100 N NAVAJO DR STE B3, PRESCOTT VALLEY, AZ 86314" with phone 480-716-3476 among many addresses for a multi-site record. The official site and Optum both say Suite **B2** and 480-610-6100 for the clinic, so B2 / 610-6100 stand; the B3 line appears to belong to a different suite occupant / mailing entry and does not conflict with the clinic's own published details.

### Verdict: PUBLISHABLE
- Verified: **3100 Navajo Dr, Suite B2, Prescott Valley, AZ 86314 · (480) 610-6100 · Mon–Fri 8:00 AM–5:00 PM, Sat/Sun closed · https://swkidney.com/locations/prescott-valley-az/ (official site, loads)**
- Category: nephrology / kidney care.

---

## 3. Genoa Healthcare – Prescott Valley — HELD (phone conflict)

Inventory entry: 3347 N Windsong Dr, Prescott Valley, pharmacy, (928) 499-6908.

### What was found, per fact

- **Address — confirmed, two independent sources.** (1) The Genoa Healthcare place listing (place_id 278407558117191, surfaced in search results): "Address: 3347 N Windsong Dr, Prescott Valley, AZ, US", "Operating Status: Active", "Primary Category: Pharmacy / Drugstore". (2) BestNeighborhood's Yavapai County community-health page, which states its hospital/pharmacy details are "sourced from CMS public files": "Genoa Healthcare, 3347 N Windsong Dr Prescott Valley, AZ 86314". ZIP 86314 from the CMS-sourced listing. Historical support: a 2016 HealthNet Arizona pharmacy directory lists "QOL Meds, 3347 N Windsong Dr, Prescott Valley, AZ" — Genoa Healthcare was formerly QoL Meds, so a pharmacy has stood at this address under Genoa's predecessor name as well. The address is also the Polara Health Windsong Center site (3345/3347 N Windsong Dr, per rehab.com / AllSober listings for Polara Health – Windsong Center), which fits Genoa's in-clinic pharmacy model (below).
- **PHONE — CONFLICT, unresolved online. This is the hold reason.**
  - **(928) 499-6908** — the inventory number — appears only in the place listing ("Phone: +19284996908"). A search for the exact number "928-499-6908" found no other corroborating source.
  - **(928) 849-6908** — BestNeighborhood / CMS public files give "928-849-6908" for the same name at the same address.
  - The two numbers differ in the exchange (499 vs 849) and each rests on a single source. Neither could be confirmed or ruled out from any official Genoa location page — no location-specific page for this pharmacy was found on genoahealthcare.com.
- **Hours — single source only.** The place listing gives Monday–Friday 8:00 AM–5:00 PM (America/Phoenix), no weekend hours listed. No second source confirms hours for this location. (For contrast, the sister Prescott Genoa at 181 Whipple St Ste P1 lists different hours, Mon–Fri 7:30 AM–4:00 PM, in its own place listing — so hours cannot be borrowed from the sister site.)
- **Official website — the company site loads; no location page found.** https://www.genoahealthcare.com/ was opened and read (2026-12-05): it loads and describes the company. Repeated searches for a Prescott Valley location page on genoahealthcare.com returned only the homepage / the place listing — no dedicated location page with this pharmacy's phone or hours was found.
- **Currently open — place listing says Active**, and the CMS-sourced listing still carries the pharmacy (BestNeighborhood, crawled 6 days before this research). No closure notice found.
- **Services — from the official site (genoahealthcare.com homepage).** Full-service pharmacy for people living with mental health conditions, substance use disorders, HIV/AIDS and other complex chronic conditions; pharmacies located inside mental health and other community clinics; medication management, pharmacists on the care team, prescription transfer help. Genoa describes itself as part of Optum / UnitedHealth Group (per UnitedHealth Group / Optum job postings found in search).

### Verdict: HELD — for a phone check
- Reason: **phone-number conflict** — (928) 499-6908 (place listing, and the inventory) vs (928) 849-6908 (CMS public files via BestNeighborhood), each single-source, with no official location page to settle it. Hours also rest on the single place listing.
- **Phone check must settle:** which of the two numbers reaches the pharmacy at 3347 N Windsong Dr, and confirm Mon–Fri 8:00 AM–5:00 PM hours.
- Everything else is ready if the phone check clears: **3347 N Windsong Dr, Prescott Valley, AZ 86314 · https://www.genoahealthcare.com/ (company site, loads; no location-specific page) · pharmacy — behavioural-health / complex-conditions pharmacy inside the Windsong Center clinic site.**

---

## Sources used (named per business)

- Lyon Orthodontics Lab: Meta AI place listing (place_id 1389597718255893); DentistsRanked Prescott Valley lists (dentistsranked.com); CountyOffice property records, N Mountain View Dr, Prescott Valley; Zillow / Prescott Real Estate listings for neighbouring N Mountain View Dr houses. No official website exists to cite.
- Southwest Kidney Institute: official location page https://swkidney.com/locations/prescott-valley-az/ (opened and read); official Prescott page https://swkidney.com/locations/prescott-az/ (hours pattern); Optum facility listing for Southwest Kidney Institute PLC, 3100 N Navajo Dr Ste B2 (optum.com); NPPES NPI Registry (B3 note only).
- Genoa Healthcare: Genoa place listing (place_id 278407558117191); BestNeighborhood Yavapai County page (CMS public files); official homepage https://www.genoahealthcare.com/ (opened and read); HealthNet 2016/2017 Arizona Pharmacy Directory (QOL Meds at the same address); rehab.com / AllSober listings for Polara Health – Windsong Center (site context).
