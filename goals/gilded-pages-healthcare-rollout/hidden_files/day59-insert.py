#!/usr/bin/env python3
import pathlib
p = pathlib.Path.home() / "workspace/BACKUP-github-websites-only/gilded-pages/index.html"
t = p.read_text()

entries = """,
{
  slug: "big-medical-loan-closet", name: "Medical Loan Closet (Catholic Charities)", category: "equipment", big: true, lastChecked: "December 1, 2026",
  img: "big-medical-loan-closet.webp",
  website: "https://www.catholiccharitiesaz.org/medical-loan-closet",
  alt: "Engraving of a charitable medical equipment loan closet in a desert town - wooden shelves stacked with walking frames, wheeled chairs, crutches and canes, a woman volunteer in her seventies with a long narrow face, pale skin, silver-white hair in a loose braid and a tall thin build, handing a wooden walking frame to a man in his forties with a square jaw, tan skin, short dark-brown hair greying at the sides and a stocky build, a lantern on the counter and desert hills through the open door",
  intro: "The lending closet of Gurley Street - free-borrowed healing gear for Prescott homes, kept by Catholic Charities.",
  locations: [
    { hold: "Prescott", address: "434 W Gurley St, Prescott", phone: "(928) 778-2531", hours: "Mon-Thu 8 AM-4 PM; Fri 8 AM-11:30 AM", note: "Per Catholic Charities' own page, checked live this run: the closet lends durable medical equipment - walkers, wheelchairs, knee scooters, crutches, canes and more - for a requested donation of $5-$40. An older appointment number, (928) 707-4687, stands in old listings but not on the current official page." }
  ]
},
{
  slug: "big-nextcare-prescott", name: "NextCare Urgent Care - Prescott", category: "urgent", big: true, lastChecked: "December 1, 2026",
  img: "big-nextcare-prescott.webp",
  website: "https://nextcare.com/locations/az/prescott/",
  alt: "Engraving of a walk-in urgent care hall in a high desert town with pine hills behind - a man healer in his fifties with a round face, ruddy skin, a balding head with a fringe of curly grey hair and a broad heavyset build, wrapping a bandage around the hand of a young woman in her twenties with an oval face, light olive skin, long wavy auburn hair and a petite build, wooden benches and a lit lantern inside a stone hall",
  intro: "The Willow Creek walk-in hall - NextCare's Prescott door, for the hurts that cannot wait.",
  locations: [
    { hold: "Prescott", address: "2062 Willow Creek Rd, Prescott", phone: "(928) 443-5103", hours: "Mon-Fri 8 AM-7 PM; Sat-Sun 8 AM-4 PM", note: "Per its official location page, checked live this run: walk-in illness and injury care, physicals, pediatrics, immunisations, labs and X-ray. The published NextCare entry (big-nextcare) covers its other towns - this Prescott hall is its own entry. One booking directory gives the ZIP as 86305 and a 9 AM weekend opening; the official page's 86301 and 8 AM opening are printed here." }
  ]
},
{
  slug: "big-now-primary-care", name: "NOW Primary Care", category: "medical", big: true, lastChecked: "December 1, 2026",
  img: "big-now-primary-care.webp",
  website: "https://www.nowprimary.care/",
  alt: "Engraving of a small primary care clinic in a high desert town - a man healer in his forties with a long angular face, medium skin, straight black hair cut short and a lean athletic build, listening with an ear trumpet to the chest of an elderly man patient in his eighties with a gaunt face, deeply tanned wrinkled skin, a long white beard and a frail thin build, seated on a wooden stool in a stone consulting room with herb bundles and glass bottles on shelves",
  intro: "The Montezuma Street family clinic - same-day primary care in the heart of Prescott.",
  locations: [
    { hold: "Prescott", address: "404 S Montezuma St Ste A, Prescott", phone: "(928) 756-0070", hours: "Mon-Fri 9 AM-5 PM; Sat-Sun closed", note: "Per its official site, checked live this run: primary care by Phil Schafer, FNP-C - same-day and sick visits, wellness exams, chronic and preventive care, medical weight loss and hormone care. Listed in the inventory under its web name, NowPrimary.Care." }
  ]
},
{
  slug: "big-walmart-vision-prescott", name: "Walmart Vision & Glasses - Prescott", category: "vision", big: true, lastChecked: "December 1, 2026",
  img: "big-walmart-vision-prescott.webp",
  website: "https://www.walmart.com/store/5303-prescott-az/vision-center?veh=seo_loc",
  alt: "Engraving of a spectacle counter inside a grand provisioning hall in a high desert town - a woman optician in her thirties with a heart-shaped face, warm brown skin, dark hair in a high bun and a medium curvy build, fitting ornate spectacles on a boy of about ten with a small round face, fair freckled skin, tousled blond hair and a skinny build, rows of spectacle frames on wooden shelves behind the counter, wagons outside on a desert road",
  intro: "The spectacle counter in Prescott's west-side grand provisioning hall - frames, lenses and eye exams at everyday prices, open seven days.",
  locations: [
    { hold: "Prescott", address: "1280 Gail Gardner Way (inside Walmart), Prescott", phone: "(928) 541-7767", hours: "Mon-Fri 9 AM-7 PM; Sat 9 AM-6 PM; Sun noon-5 PM", note: "Retail optical and optometry inside Walmart Store 5303 - glasses, contact lenses and eye exams. Hours per Walmart's own store listing, checked this run; the store's own number is (928) 541-0071 - this number is the Vision Center's own. Prescott's second Walmart, on State Route 69, keeps its own vision counter under a different number." }
  ]
},
{
  slug: "big-margaret-morris-center", name: "Margaret T. Morris Center", category: "nursing", big: true, lastChecked: "December 1, 2026",
  img: "big-margaret-morris-center.webp",
  website: "https://adultcareservices.org/",
  alt: "Engraving of a quiet residential memory care home in a high desert town at dusk - a woman caregiver in her sixties with a soft square face, light skin, grey hair in a neat low bun and a sturdy medium build, walking arm in arm in a walled garden with an elderly woman resident in her nineties with a small pointed face, very pale skin, thin white hair in soft waves and a tiny frail build, pine trees and a stone cottage with warm lamplit windows behind them",
  intro: "The Sunset Avenue memory-care house - a home kept only for elders living with Alzheimer's and dementia.",
  locations: [
    { hold: "Prescott", address: "878 Sunset Ave, Prescott", phone: "(928) 445-6633", hours: "Open 24 hours (residential)", note: "Per its operator's own site, checked live this run: a residential assisted living community dedicated solely to memory care since 1999, 57 beds, run by the nonprofit Adult Care Services. It is NOT the society's day center: the Adult Care Services office stands at 844 Sunset Ave on (928) 771-2335, and the Susan J. Rheem Adult Day Center stands in Prescott Valley. Third-party referral numbers for this house stand in directories - the number printed here is the house's own." }
  ]
},
{
  slug: "big-billet-health", name: "Billet Health - Prescott Valley", category: "home", big: true, lastChecked: "December 1, 2026",
  img: "big-billet-health.webp",
  website: "https://billethealth.com/arizona/prescott-valley/community-support-center/",
  alt: "Engraving of a home care support center in a high desert valley town - a woman coordinator in her forties with a triangular face, deep tan skin, black hair in a thick single plait and a tall sturdy build, seated at a wooden table with a map and a lantern, guiding an elderly man in his seventies with a broad weathered face, light skin, short white hair and a heavy build in a wheeled chair, desert road and low hills through the window",
  intro: "The wayfinders of State Route 69 - a support center that joins Prescott Valley homes to the care they need.",
  locations: [
    { hold: "Prescott Valley", address: "8508 E State Route 69, Prescott Valley", phone: "(928) 775-8477", hours: "By appointment (official - no clock hours published)", note: "Per Billet Health's own page for this hall, checked live this run: the Billet Community Support Center is a care-coordination and navigation center - it connects people to in-home services rather than standing as a walk-in home-health office. The toll-free line (833) 224-5538 also reaches the company; the number printed here is this hall's own local line." }
  ]
},
{
  slug: "big-accentcare-prescott-valley", name: "AccentCare Personal Care - Prescott Valley", category: "home", big: true, lastChecked: "December 1, 2026",
  img: "big-accentcare-prescott-valley.webp",
  website: "https://www.accentcare.com",
  alt: "Engraving of a home care aide visiting a cottage in a high desert valley town - a man aide in his thirties with a narrow face, medium brown skin, wavy dark hair to his shoulders and a slim build, carrying a healer's satchel and a lantern up a stone path to a cottage door where a woman in her sixties with a long oval face, fair skin, copper-red hair in a loose knot and a plump build waits smiling, dry grass hills behind",
  intro: "The Navajo Drive home-keepers - personal care brought to Prescott Valley doors by the AccentCare company.",
  locations: [
    { hold: "Prescott Valley", address: "3050 N Navajo Dr Ste 110, Prescott Valley", phone: "(928) 632-5219", hours: "Mon-Fri 8 AM-5 PM", note: "Per AccentCare's own location finder, checked live this run: personal (non-medical) home care - bathing, dressing, meals, companionship and respite - across Coconino and Yavapai counties, administered from this office. SUITE NOTE: the inventory and one place record give Suite 100; the company's own finder and local sources give Suite 110, printed here. Distinct from the Payson hall (big-accentcare, (928) 404-8000)." }
  ]
}
"""

anchor = "}\n\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);"
assert anchor in t, "BIG_VENDORS closing anchor not found"
slugs = ["big-medical-loan-closet","big-nextcare-prescott","big-now-primary-care","big-walmart-vision-prescott","big-margaret-morris-center","big-billet-health","big-accentcare-prescott-valley"]
for s in slugs:
    assert f'slug: "{s}"' not in t, f"slug already present: {s}"
t = t.replace(anchor, "}" + entries + "\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);", 1)
p.write_text(t)
print("inserted", len(slugs), "entries")
