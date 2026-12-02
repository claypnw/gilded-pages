# Gilded Pages Healthcare Rollout — Day 59 Research C
Date researched: 2026-12-01 (Arizona time)
Town: Prescott, AZ
Scope: 2 businesses, web evidence only. Nothing published, index.html not edited.

---

## 1. Walmart Vision & Glasses – Prescott (Gail Gardner Way)

**Verdict: PUBLISHABLE — distinct Prescott entry, verified on web evidence.**

- **Exact current name:** Walmart Vision and Glasses (Walmart's current branding; also listed as "Walmart Vision & Glasses" / "Walmart Vision Center"). Walmart store #5303.
- **Street address:** 1280 Gail Gardner Way, Prescott, AZ 86305 — inside Walmart Supercenter #5303.
  - Inventory address (1280 Gail Gardner Way, Prescott, inside Walmart) matches exactly. ZIP 86305 is confirmed by the Walmart store listing for #5303 (also shown in a Subway-in-Walmart listing and a Walmart #5303 job listing, both "1280 Gail Gardner Way, Prescott, AZ 86305").
- **Phone:** (928) 541-7767 — the Vision Center's own number, matches the inventory.
  - This is NOT the main store number, (928) 541-0071, and NOT the pharmacy number, (928) 541-0562. Walmart's locator data keeps all three separate for this same address.
- **Hours (Vision Center, from Walmart's own locator data):**
  - Monday–Friday: 9:00 AM – 7:00 PM
  - Saturday: 9:00 AM – 6:00 PM
  - Sunday: 12:00 PM – 5:00 PM
  - Timezone America/Phoenix. Operating status: Active.
  - Note: these are the Vision Center hours, not the Supercenter hours (6:00 AM – 11:00 PM daily).
- **Official website:** https://www.walmart.com/store/5303-prescott-az/vision-center?veh=seo_loc
  - **Live check: BOT-BLOCKED, not dead.** A direct fetch (browser.open, 2026-12-01) returned Walmart's "Robot or human? Activate and hold the button to confirm that you're human" challenge page. A curl fetch returned HTTP 200 but the body contains captcha markers — i.e. a bot challenge, not the store content. This is the known Walmart bot-block noted in the task, not a broken link. The URL itself is the correct official store-5303 Vision Center URL, as returned verbatim by Walmart's own locator data in search results, and should be used as the entry's website.
- **What it does:** Eyecare center / optician inside the Walmart Supercenter — glasses and frames, contact lenses, readers, sunglasses and vision-care accessories; eye exams may be offered through an independent/licensed optometrist (call the Vision Center number to confirm exam availability and book).

### Conflicts found — and how they resolve
1. **A different phone, (928) 445-3933, appears for "Walmart Vision Center in Prescott" on optix-now.com.** That number belongs to the OTHER Prescott Walmart — the store at 3050 E State Route 69 (Walmart #1417), where an in-store sign lists independent optometrist Dr. Gerdes at 928-445-3933 with Mon–Wed exam hours (per that store's Instagram post). Prescott has two Walmart Supercenters (#5303 Gail Gardner Way and #1417 E State Route 69), and third-party optical directories conflate them. Walmart's own locator data for #5303 consistently gives (928) 541-7767 across repeated searches. **Use (928) 541-7767 for this entry.**
2. **Generic "Walmart Vision Center hours" sites** (whathours.com, ncesc.com, consultingtimes.com, Groupon) give chain-wide typical hours (e.g. 11 AM–8 PM) that differ from this store's locator hours. They are not store-specific; disregard them in favour of the Walmart locator hours above.
3. **Prescott Valley is a separate location, not this one:** Walmart Vision & Glasses, 3450 N Glassford Hill Rd, Prescott Valley, store #3730, (928) 499-3152, same weekly hours pattern. Do not merge.

### Distinctness
Payson and Cottonwood Walmart Vision counters are already published; this is a different store (#5303), different street address, different phone, and a different town (Prescott). Not a duplicate.

### Suggested entry data
- Category: vision
- Name: Walmart Vision & Glasses – Prescott
- Address: 1280 Gail Gardner Way, Prescott, AZ 86305 (inside Walmart Supercenter)
- Phone: (928) 541-7767
- Hours: Mon–Fri 9 AM–7 PM; Sat 9 AM–6 PM; Sun 12 PM–5 PM
- Website: https://www.walmart.com/store/5303-prescott-az/vision-center?veh=seo_loc (bot-blocked to automated fetches; correct official URL)

Sources: Walmart locator data via search (walmart.com store 5303 Vision Center listing, returned in three separate searches with identical address/phone/hours); Walmart store 5303 Facebook page (store phone 541-0071, for contrast); Walmart #1417 Instagram/Facebook (445-3933 / Dr. Gerdes at 3050 E State Route 69); optix-now.com Prescott listing (the conflicting 445-3933 — see conflict note); Walmart locator PDF listing stores 1417 / 5303 / 3730 side by side.

---

## 2. Margaret T. Morris Center (Adult Care Services) — Prescott

**Verdict: PUBLISHABLE as a corrected, separate entry — verified on web evidence alone, including the operator's own official site. No phone call needed for this entry.**

- **Exact current name:** The Margaret T. Morris Center
- **Street address:** 878 Sunset Avenue, Prescott, AZ 86305 (also written 878 Sunset Ave)
- **Phone:** (928) 445-6633 — confirmed on the operator's official site. Fax (928) 445-5368.
- **Hours:** Open 24 hours / 24-7 operation — it is a residential facility, not a day program with office hours.
  - Yavapai College's community resource listing (a resource of Adult Care Services) states "24/7 Operation" for this address and phone.
  - assistedlivingcenter.com lists hours as 0:00–23:59 every day of the week; CareScout lists 24-hour supervision / 24-hour call system.
  - Publish as "Open 24 hours" (residential care). Do NOT use the Adult Care Services admin office hours (Mon–Fri 8:00 AM–4:30 PM, for 844 Sunset Ave) for this entry.
- **Official website:** https://adultcareservices.org/
  - **Live check: LIVE.** curl on 2026-12-01 returned HTTP 200 at https://adultcareservices.org/. Page content fetched successfully (no bot-block). The homepage itself lists both programs with their own addresses and phones, including: "The Margaret T. Morris Center, 878 Sunset Avenue, Prescott, AZ 86305, Phone: (928) 445-6633" — separate from "Adult Care Services, 844 Sunset Avenue, Prescott, AZ 86305, Phone: (928) 771-2335."
- **What it is — corrected description:** NOT an adult day center. It is a **residential assisted living community dedicated solely to memory care** — for people with Alzheimer's disease, other dementias, and memory loss.
  - Operator's own words (adultcareservices.org): "Since 1999, The Margaret T. Morris Center, Northern Arizona's only specialized assisted living community dedicated to memory care…" Adult Care Services is the nonprofit management company/operator.
  - 57-bed / up-to-57-resident secured community (Arizona license AL2349C, per seniorlivingnearme.org and seniorcarehomes.com), neighbourhood-style design, divided into neighbourhoods by residents' abilities, certified caregivers, healthcare monitoring and medication management overseen by a medical director and RNs, personal care, meals, life-enrichment programmes, respite care, and an award-winning therapeutic/sensory garden. Described by Where You Live Matters / ASHA as the only local nonprofit, free-standing assisted living community solely specialising in Alzheimer's and dementia care, opened 1999; named Best Assisted Living in the Daily Courier 2024 Readers' Choice Awards.
  - Category suggestion for the publisher: a memory care / assisted living type category (e.g. the directory's existing senior/memory-care grouping) — not "adult day care."

### The three-way distinction (the Day 58 confusion, resolved)
1. **The Margaret T. Morris Center — 878 Sunset Ave, Prescott — (928) 445-6633** — THIS entry. Residential assisted living, memory care only, 24/7. **Publishable now.**
2. **Adult Care Services (admin) — 844 Sunset Ave, Prescott, AZ 86305 — (928) 771-2335** — the nonprofit management company for both centres. This is the separate entry that remains **HELD pending a phone call to (928) 771-2335**. Nothing in this research lifts that hold, and this entry must not be merged with it — different address (844 vs 878 Sunset Ave), different phone, different function (admin/management vs residential facility).
3. **The Susan J. Rheem Adult Day Center — 3407 N. Windsong Dr., Prescott Valley, AZ 86314 — (928) 775-3563** — the actual adult day programme, run by the same operator, but in Prescott Valley. Distinct entry, distinct town. The Margaret T. Morris Center is not this.

### Conflicts / stale sources to watch
- **Old directories list a Prescott Susan J. Rheem day-centre location at 826 Sunset Ave, Prescott (928) 445-6384** (e.g. an old Yavapai County resource directory, and azbw.com listing "Susan J Rheem & Amy Geissler, 826 Sunset Ave… 928-771-2335 x102"). The operator's current official site lists only the Prescott Valley address (3407 N. Windsong Dr.) for Susan J. Rheem. Treat the 826 Sunset Ave day-centre address as stale/historical — do not use it to reclassify the Margaret T. Morris Center as a day centre.
- **Third-party referral numbers are not the facility's phone:** seniorcarehomes.com pushes (480) 805-5755 and assistedlivingcenter.com pushes (800) 755-1458 for pricing/tours. Both sites also confirm the facility's own number, (928) 445-6633, for reaching residents/the centre. **Use (928) 445-6633 only.**
- **care.com miscategorises it** as a "behavioral health facility" offering substance-abuse treatment and psychiatric services. That does not match the operator's site or any other source; disregard.
- Caring.com's adult-day-care roundup lists Margaret T. Morris under adult day care — that is the day-centre conflation again; the operator's own description (residential assisted living, since 1999) governs.

Sources: adultcareservices.org homepage (fetched 2026-12-01; HTTP 200 by curl the same day) — name, address, phone, fax, operator relationship, and the 844 Sunset Ave / 771-2335 admin listing printed separately on the same page; Yavapai College iShelter resource page (878 Sunset Ave, 928-445-6633, "residential assisted living environment for people with Alzheimer's Disease and other dementias," 24/7 operation, resource of Adult Care Services); Where You Live Matters community profile (nonprofit, memory-care-only, opened 1999, 928-445-6633); CareScout (878 Sunset Avenue, Prescott, AZ 86305, Assisted Living + Memory Care, (928) 445-6633, 24-hour supervision); seniorlivingnearme.org / seniorcarehomes.com (57 residents, license AL2349C); Prescott Woman Magazine, "Compassionate Care" (Adult Care Services nonprofit, Margaret T. Morris Center as its assisted-living programme, adultcareservices.org).

---

## Summary table

| Business | Verdict | Phone to publish | Website status |
|---|---|---|---|
| Walmart Vision & Glasses – Prescott (1280 Gail Gardner Way, #5303) | Publishable, distinct | (928) 541-7767 | Official Walmart URL correct; bot-blocked (Robot-or-human / captcha) to automated fetches — not dead |
| Margaret T. Morris Center (878 Sunset Ave) | Publishable as corrected separate entry — residential memory care, not adult day | (928) 445-6633 | adultcareservices.org LIVE (HTTP 200, content fetched) |

Still held, untouched by this research: Adult Care Services admin, 844 Sunset Ave, Prescott — held pending a phone call to (928) 771-2335.
