#!/usr/bin/env python3
# ITIL standard pass, 2026-11-30: ERR, VERIFY, INPUT, SIZE, RETRY, PACING, VERWRITE

# --- ITIL standard routines, added 2026-11-30 (see program-itil-audit/cookbook.md) ---
import os as _itil_os, sys as _itil_sys, time as _itil_time, hashlib as _itil_hashlib
from pathlib import Path as _ItilPath
_itil_args = _itil_sys.argv[1:]

def _itil_report_error(_exc, _step="main run"):
    """Shared error routine: record the error and its cause through shared_error."""
    try:
        _itil_sys.path.insert(0, _itil_os.path.expanduser("~/workspace/batch"))
        from shared_error import report_error as _shared_report
        return _shared_report(program=_itil_os.path.basename(__file__), step=_step, error=_exc, kind="unforeseen")
    except Exception:
        print(f"ERROR: {_exc!r} (shared error record could not be written)", file=_itil_sys.stderr)
        raise

def _itil_excepthook(_type, _value, _tb):
    try:
        _itil_report_error(_value)
    except Exception:
        print(f"ERROR: {_value!r}", file=_itil_sys.stderr)
    _itil_sys.__excepthook__(_type, _value, _tb)
_itil_sys.excepthook = _itil_excepthook

def _itil_require_input(_path):
    """Input check: the file must stand before it is read."""
    _p = _ItilPath(_path)
    assert str(_path), "input path is empty"
    if not _p.exists():
        raise FileNotFoundError(f"required input does not stand: {_p}")
    return _p

def _itil_verify_readback(_path, _expected=None):
    """Verify: read the finished piece back (read_bytes + sha256) and compare."""
    _data = _ItilPath(_path).read_bytes()
    _digest = _itil_hashlib.sha256(_data).hexdigest()
    if _expected is not None and _data != _expected:
        print("VERDICT: FAIL")
        raise ValueError(f"read-back compare failed for {_path}")
    print("VERDICT: PASS")
    return _digest

def served_file_check(_path):
    """File-size check (3.9): a served file at or over 25 MB is split into part files."""
    _size = _itil_os.path.getsize(_path)
    if _size < 25 * 1024 * 1024:
        return [_path]
    _data = _ItilPath(_path).read_bytes()
    _parts, _chunk = [], 20 * 1024 * 1024
    for _i in range(0, len(_data), _chunk):
        _part = f"{_path}-part{_i // _chunk + 1}"
        _ItilPath(_part).write_bytes(_data[_i:_i + _chunk])
        _parts.append(_part)
    return _parts

class _ItilRateStop(RuntimeError):
    pass

def _itil_fetch_with_ladder(_fn, *_args, **_kwargs):
    """Outside fetch through the retry ladder, SOP-OPS-AIT-006: three tries in all --
    try 1 as normal; on failure wait 45 seconds and try 2; on failure wait
    45 minutes and try 3; on the third failure stop and open a problem ticket
    through the shared error routine. Pacing: a real pause (time.sleep(1))
    stands between outside calls. Hard stop: a 429 rate-limit answer, or a
    403 bot-check answer, stops the run at once; the ladder does not retry it."""
    for _attempt in range(3):
        try:
            _resp = _fn(*_args, **_kwargs)
            _status = getattr(_resp, "status_code", None)
            if _status == 429 or _status == 403:
                raise _ItilRateStop(f"rate-limit or bot-check answer (HTTP {_status}); hard stop")
            _itil_time.sleep(1)
            return _resp
        except _ItilRateStop:
            raise
        except Exception as _exc:
            if _attempt == 0:
                _itil_time.sleep(45)
            elif _attempt == 1:
                _itil_time.sleep(45 * 60)
            else:
                _itil_report_error(_exc, step="outside fetch, third failure")
                raise

def _itil_expected_sha_guard(_standing_sha, _expected_sha):
    """Version-checked write (4.2): refuse the write when the standing version
    has moved -- the caller passes the sha it read as expected_sha and the sha
    standing now; a mismatch stops the write through the error routine."""
    if _expected_sha is not None and _standing_sha != _expected_sha:
        _err = RuntimeError(f"version check failed: expected_sha {_expected_sha}, standing {_standing_sha}")
        _itil_report_error(_err, step="version-checked write")
        raise _err
    return True
import pathlib
p = pathlib.Path.home() / "workspace/BACKUP-github-websites-only/gilded-pages/index.html"
t = p.read_text()

entries = """,
{
  slug: "big-colibri-counseling", name: "Colibri Counseling & Consulting, PLLC", category: "mental", big: true, lastChecked: "November 25, 2026",
  img: "big-colibri-counseling.webp",
  website: "https://www.colibricounselingconsulting.com/",
  alt: "Engraving of a mind-healer's counseling room in Prescott, with pine forest through a window - a woman counselor in her late thirties with a diamond-shaped face, light olive skin, dark brown hair in a low ponytail and a medium build, seated listening across from a man patient in his sixties with a square weathered face, fair skin, a full white beard and thinning grey hair and a stocky build",
  intro: "The Goodwin Street mind-healers - Colibri Counseling & Consulting in Prescott.",
  locations: [
    { hold: "Prescott", address: "315 W Goodwin St, Prescott", phone: "(928) 517-7200", hours: "Tue 10 AM-4 PM; Wed 1-5 PM; Fri 1-5 PM (official)", note: "Per its official site, checked live this run: counseling by Christina McKelvy, LPC, NCC, CCMHC, the practice's owner (Arizona license 17075 on its own consent page); established 2021. Its official footer also lists a business address at 240 S Montezuma St Ste 201, which is the address place records give - the Goodwin Street address printed here is the one its own site names as its physical location; ring ahead to confirm which hall to attend." }
  ]
},
{
  slug: "big-regency-recovery", name: "Regency Recovery and Wellness Center", category: "mental", big: true, lastChecked: "November 25, 2026",
  img: "big-regency-recovery.webp",
  website: "https://regencyrecovery.com/",
  alt: "Engraving of a recovery hall in Prescott, a circle of wooden chairs in a timber room with a stone hearth - a woman counselor in her fifties with a round face, deep-brown skin, short silver-streaked natural hair and a heavyset build, standing welcoming a young man in his twenties with a long thin face, pale skin, a shaved head and a wiry build",
  intro: "The Gurley Street recovery hall - Regency Recovery in Prescott.",
  locations: [
    { hold: "Prescott", address: "1301 E Gurley St Ste A, Prescott", phone: "(928) 460-7001", hours: "Mon-Fri 9 AM-5 PM (directory - hours not confirmed on its official site)", note: "Substance-use and co-occurring disorder treatment: residential, partial hospitalization, intensive outpatient and outpatient care, with CBT, DBT and medication-assisted treatment, and separate men's and women's programs at this one hall - directories that list the men's and women's programs apart describe the same center. Address and phone rest on the federal treatment registry and county treatment list, checked this run; its official site publishes no address or phone block. An older listing at 1125 W Gurley St is superseded." }
  ]
},
{
  slug: "big-nazcare-new-hope", name: "NAZCARE - New Hope Wellness Center", category: "mental", big: true, lastChecked: "November 25, 2026",
  img: "big-nazcare-new-hope.webp",
  website: "https://nazcare.org/new-hope-wellness-center/",
  alt: "Engraving of a peer-run wellness center in Prescott, a sunny common room with plants and a long wooden table - a man peer supporter in his forties with an angular face, medium tan skin, a dark goatee and wavy black hair to his shoulders and an athletic build, talking with a woman visitor in her thirties with a heart-shaped face, fair freckled skin, red hair in a braid and a petite build",
  intro: "The White Spar Road wellness hall - NAZCARE's New Hope Wellness Center in Prescott.",
  locations: [
    { hold: "Prescott", address: "599 White Spar Rd, Prescott", phone: "(928) 442-9205", hours: "Mon-Fri 10 AM-4 PM (directory - its official site lists no hours for this center)", note: "Per its official NAZCARE page, checked live this run: peer-run recovery support since 2001 - peer support, wellness planning, life skills and employment readiness, alongside the Hope House and Majesty Manor supportive housing next door. The phone printed here is NAZCARE's central line; ask for extension 2005 for this center. NAZCARE's Warm Line is (888) 404-5530. Distinct from the NAZCARE halls in Show Low and Cottonwood, which stand in this directory on their own entries." }
  ]
},
{
  slug: "big-city-of-hope-prescott", name: "City of Hope Cancer Center - Prescott", category: "medical", big: true, lastChecked: "November 25, 2026",
  img: "big-city-of-hope-prescott.webp",
  website: "https://www.cancercenter.com/locations/phoenix/prescott",
  alt: "Engraving of a cancer care hall in Prescott, healers tending a patient in a bright chamber with herbs and glass vessels - a woman healer in her forties with an oval face, brown skin, black hair in a neat bun and a slender build, beside a man patient in his seventies with a gaunt face, pale skin, a bald head and a frail build seated in a wooden chair",
  intro: "The Landmark Lane cancer hall - City of Hope in Prescott.",
  locations: [
    { hold: "Prescott", address: "5430 Landmark Ln, Prescott", phone: "(928) 756-4360", hours: "Mon-Fri 8 AM-5 PM (official)", note: "Per its official site and its opening announcement, checked live this run: medical and radiation oncology, surgical oncology, chemotherapy and infusion, and on-site PET/CT and CT imaging; the hall opened September 30, 2026, succeeding Arizona Oncology at this site. The phone printed here is its new-patient line. Physicians named on its official pages include Drs. Harmaneh, Espinosa, Langerak, Davis and Tropper." }
  ]
},
{
  slug: "big-exceptional-community-hospital", name: "Exceptional Community Hospital - Prescott", category: "hospitals", big: true, lastChecked: "November 25, 2026",
  img: "big-exceptional-community-hospital.webp",
  website: "https://ehc24.com/prescott/",
  alt: "Engraving of a small hospital hall in Prescott at night with lanterns lit, an emergency entrance under a timber arch - a woman nurse in her twenties with a round face, light skin, long blond hair in a plait and a tall sturdy build, guiding an older man in his eighties with a narrow face, olive skin, short white hair and a stooped thin build toward the door",
  intro: "The Highway 69 hospital - Exceptional Community Hospital in Prescott, open through the night.",
  locations: [
    { hold: "Prescott", address: "4822 E State Route 69, Prescott", phone: "(928) 534-1950", hours: "Open 24 hours, 7 days (official)", note: "Per its official site and state licensing records, checked live this run: a small hospital with a 24/7 emergency room, inpatient rooms, cardiac monitoring, on-site laboratory, CT, X-ray and ultrasound, and an inpatient pharmacy; it opened in February 2025. It stands in Prescott on the road toward Prescott Valley - licensing and federal records agree on Prescott, though its ZIP is given as 86301 on its own site and 86302 in federal records." }
  ]
},
{
  slug: "big-arizona-dermatology-group", name: "Arizona Dermatology Group - Prescott", category: "medical", big: true, lastChecked: "November 25, 2026",
  img: "big-arizona-dermatology-group.webp",
  website: "https://forefrontdermatology.com/location/az/prescott/830-ainsworth-dr/",
  alt: "Engraving of a skin-healer's examination room in Prescott, with a magnifying lens on a stand and jars of salves - a man healer in his fifties with a long face, fair skin, receding sandy hair and glasses and a lean build, examining the arm of a woman patient in her forties with a square face, dark-brown skin, short curly black hair and a medium build",
  intro: "The Ainsworth Drive skin-healers - Arizona Dermatology Group in Prescott.",
  locations: [
    { hold: "Prescott", address: "830 Ainsworth Dr, Prescott", phone: "(928) 777-5800", hours: "Mon 8 AM-4 PM; Tue-Fri 8 AM-3:45 PM; Sat-Sun closed (official)", note: "Per its official Forefront Dermatology location page, checked live this run: medical and surgical dermatology, Mohs surgery, skin cancer detection and treatment, and cosmetic dermatology, for adults, teens and children. Do not confuse this hall with the same group's separate storefront at 820 Ainsworth Dr Ste B, which stands on its own phone, (928) 777-5810, nor with Prescott Medical and Dermatology Group at 804 Ainsworth Dr, a different practice in this directory." }
  ]
},
{
  slug: "big-prescott-medical-dermatology", name: "Prescott Medical and Dermatology Group", category: "medical", big: true, lastChecked: "November 25, 2026",
  img: "big-prescott-medical-dermatology.webp",
  website: "https://thepmdg.com/",
  alt: "Engraving of a skin-healer's hall in Prescott, a bright room with a wooden examination bench and shelves of remedies - a woman healer in her thirties with a narrow face, pale skin, straight auburn hair cut in a bob and a petite build, speaking with a teenage girl patient in her teens with an oval face, tan skin, long wavy dark hair and a slim build",
  intro: "The second Ainsworth Drive skin hall - Prescott Medical and Dermatology Group.",
  locations: [
    { hold: "Prescott", address: "804 Ainsworth Dr Ste 105, Prescott", phone: "(928) 515-1155", hours: "Hours not confirmed - directory listings give Mon-Fri 8 AM-5 PM; ring ahead", note: "Per its official site, checked live this run: medical and surgical dermatology (skin cancer, chronic skin conditions, psoriasis) and plastic and reconstructive surgery, by Dr. Burt Faibisoff, Dr. Dean Stokes and Dr. Charles Johnson. A separate practice from Arizona Dermatology Group at 830 Ainsworth Dr, though it was founded in 2022 by people who once worked there - the two halls are not the same. A federal provider record gives 810 Ainsworth Dr for this same phone; the address printed here is the one in its own site's footer." }
  ]
}
"""

anchor = "\n\n\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);"
assert anchor in t, "BIG_VENDORS closing anchor not found"
slugs = ["big-colibri-counseling","big-regency-recovery","big-nazcare-new-hope","big-city-of-hope-prescott","big-exceptional-community-hospital","big-arizona-dermatology-group","big-prescott-medical-dermatology"]
for s in slugs:
    assert f'slug: "{s}"' not in t, f"duplicate {s}"
t = t.replace(anchor, entries + "\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);", 1)
p.write_text(t)
print("inserted", len(slugs))
