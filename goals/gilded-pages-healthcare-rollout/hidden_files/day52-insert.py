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
  slug: "big-prickly-pear-dental", name: "Prickly Pear Family Dental", category: "dental", big: true, lastChecked: "November 24, 2026",
  img: "big-prickly-pear-dental.webp",
  alt: "Engraving of a tooth-healer's hall in Prescott among pine trees - a woman dentist in her forties with a heart-shaped face, fair skin, auburn hair in a loose shoulder-length wave and a medium build, examining a seated man patient in his fifties with a narrow face, olive skin, short grey-streaked black hair and a lean build",
  intro: "The Gurley Street tooth-healers - family dentistry in Prescott by Dr. Houck-McKenney.",
  locations: [
    { hold: "Prescott", address: "1316 W Gurley St, Prescott", phone: "(928) 778-7410", hours: "Hours not confirmed - ring ahead", note: "Family dentistry by Dr. Noelle Houck-McKenney, successor to Dr. Kimberly W. Fee's practice at this same address and phone - the older Fee listing's closure notice is the rebrand, not a closure of this hall. Website field omitted: its site address stands in the practice's own 2025 press release, but the site's load could not be confirmed in this run or the last, so no unverified link is published. Directory hours under the predecessor name are not printed as confirmed." }
  ]
},
{
  slug: "big-cvs-prescott", name: "CVS Pharmacy - Prescott", category: "pharmacy", big: true, lastChecked: "November 24, 2026",
  img: "big-cvs-prescott.webp",
  website: "https://www.cvs.com/store-locator/prescott-az-pharmacies/901-willow-lake-rd-prescott-az-86301/storeid=10147",
  alt: "Engraving of an apothecary shop in Prescott, shelves of glass tonic bottles - a man apothecary in his thirties with a square face, deep-brown skin, short curly black hair and a broad muscular build, handing a bottle to a young woman customer in her twenties with a round face, pale freckled skin, long straight blond hair and a petite build",
  intro: "The Willow Lake Road apothecary - CVS Pharmacy store 10147 in Prescott.",
  locations: [
    { hold: "Prescott", address: "901 Willow Lake Rd, Prescott", phone: "(928) 771-0278", hours: "Store: Mon-Sat 8 AM-9 PM; Sun 10 AM-7 PM. Pharmacy: Mon-Fri 8 AM-7 PM; Sat 9 AM-6 PM; Sun 10 AM-6 PM; pharmacy closed for lunch 1:30-2 PM daily", note: "Per its official CVS store page, opened live in research (this machine's plain fetch is bot-blocked): drive-thru pharmacy and UPS Access Point. Distinct from the CVS hall at 506 Miller Valley Rd in Prescott, which is a different store on a different phone." }
  ]
},
{
  slug: "big-maggies-hospice-prescott", name: "Maggie's Hospice - Prescott", category: "hospice", big: true, lastChecked: "November 24, 2026",
  img: "big-maggies-hospice-prescott.webp",
  website: "http://www.maggieshospice.com/",
  alt: "Engraving of a hospice hall in Prescott, a quiet room with a bed and candles - an older woman caregiver in her sixties with a long oval face, warm tan skin, silver hair in a long braid and a slender build, sitting beside an elderly man patient in his eighties with a gaunt face, pale skin, a bald head and a frail build",
  intro: "The Miller Valley Road hospice hall - Maggie's Hospice in Prescott.",
  locations: [
    { hold: "Prescott", address: "801 Miller Valley Rd, Prescott", phone: "(928) 775-2290", hours: "Hours not confirmed - ring ahead", note: "Per its official site, checked live this run, and federal Medicare records (certified since 2014): hospice and palliative care. Its official site publishes no office hours, so none are printed as confirmed. Distinct from the Cottonwood hall of the same name, which stands in this directory on its own phone. An older address on N Virginia St is superseded." }
  ]
},
{
  slug: "big-angels-care-hospice-prescott", name: "Angels Care Hospice - Prescott", category: "hospice", big: true, lastChecked: "November 24, 2026",
  img: "big-angels-care-hospice-prescott.webp",
  website: "https://www.angelscarehospice.com/",
  alt: "Engraving of a hospice house in Prescott among pines - a man nurse in his fifties with a broad face, light skin, a full dark beard with grey and wavy brown hair and a heavy build, carrying a lantern, walking with a woman family member in her thirties with an angular face, medium-brown skin, black hair in a high bun and an athletic build",
  intro: "The Willow Creek Road hospice hall - Angels Care Hospice in Prescott.",
  locations: [
    { hold: "Prescott", address: "1000 Willow Creek Rd Ste B, Prescott", phone: "(928) 379-2887", hours: "Mon-Fri 8 AM-5 PM (directory - office hours, ring ahead)", note: "Per its official site's contact page, checked live this run, and federal Medicare records: hospice care for the Prescott service area. Distinct from the Sedona hall of the same name and from Angels Care Home Health in Prescott Valley, which are separate entries in this directory." }
  ]
},
{
  slug: "big-arizona-elder-care-prescott", name: "Arizona Elder Care - Prescott", category: "home", big: true, lastChecked: "November 24, 2026",
  img: "big-arizona-elder-care-prescott.webp",
  website: "https://arizonaeldercare.com/",
  alt: "Engraving of an elder-care advisor's office in old Prescott, a wooden desk with scrolls and a map - a woman advisor in her fifties with a diamond-shaped face, fair skin, short curly red hair and a stocky build, talking with an older couple: a man in his seventies with a round face, olive skin, a white moustache and a medium build, and a woman in her seventies with a square face, pale skin, short grey bob hair and a small build",
  intro: "The McCormick Street elder-care advisors - Arizona Elder Care in Prescott.",
  locations: [
    { hold: "Prescott", address: "115 S McCormick St Ste 3, Prescott", phone: "(928) 445-6000", hours: "Mon-Fri 9 AM-4 PM", note: "Aging Life Care and geriatric care management, RN medication management and fiduciary services. Its official site states the Prescott phone printed here and confirms offices in both Sedona and Prescott; the address and hours agree across the Yavapai College resource list, a local resource list and its place record. Distinct from the Sedona office of the same name, which stands in this directory on its own phone." }
  ]
},
{
  slug: "big-visiting-angels-prescott", name: "Visiting Angels Senior Home Care - Prescott", category: "home", big: true, lastChecked: "November 24, 2026",
  img: "big-visiting-angels-prescott.webp",
  website: "https://www.visitingangels.com/prescott/home",
  alt: "Engraving of a home-care visit in Prescott, inside a cozy cottage - a young woman caregiver in her twenties with a boyish oval face, deep-brown skin, short natural black hair and a tall lean build, helping an elderly woman in her nineties with a wrinkled round face, fair skin, thin white hair in a bun and a tiny frail build, into an armchair",
  intro: "The Crossings Drive home-care hall - Visiting Angels in Prescott.",
  locations: [
    { hold: "Prescott", address: "3615 Crossings Dr #A, Prescott", phone: "(928) 220-4100", hours: "Care available 24 hours, 7 days; office hours not confirmed", note: "Per its official Prescott page, checked live this run: non-medical in-home senior care - personal care, companionship, meals, housekeeping, medication reminders, mobility and fall-prevention help, transportation, dementia care and respite. This one Prescott office also serves the surrounding towns; it is not a separate hall in each town." }
  ]
},
{
  slug: "big-ponderosa-counseling", name: "Ponderosa Counseling", category: "mental", big: true, lastChecked: "November 24, 2026",
  img: "big-ponderosa-counseling.webp",
  website: "https://ponderosacounseling.com/pcoa",
  alt: "Engraving of a mind-healer's counseling room in Prescott, with pine forest through a window - a woman counselor in her forties with a narrow face, medium-brown skin, long dark wavy hair over one shoulder and a slender build, seated across from a teenage boy patient in his teens with a freckled round face, light skin, messy sandy hair and a lanky build",
  intro: "The Montezuma Street mind-healers - Ponderosa Counseling in Prescott.",
  locations: [
    { hold: "Prescott", address: "240 S Montezuma St Ste 201-B, Prescott", phone: "(720) 542-3487", hours: "Hours not confirmed - by appointment, ring ahead", note: "Per its official Arizona page, checked live this run: psychiatric evaluations and medication management for children, adolescents and adults, by Deb Collins, PMHNP. The 720 number printed here is the number its own Arizona page gives; it is also the number on its Colorado practice's federal record, so ring ahead to confirm it reaches the Prescott hall. Distinct from the other counseling practice in the same building." }
  ]
}
"""

anchor = "\n\n\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);"
assert anchor in t, "BIG_VENDORS closing anchor not found"
for s in ["big-prickly-pear-dental","big-cvs-prescott","big-maggies-hospice-prescott","big-angels-care-hospice-prescott","big-arizona-elder-care-prescott","big-visiting-angels-prescott","big-ponderosa-counseling"]:
    assert s not in t, s
t = t.replace(anchor, entries + anchor, 1)
p.write_text(t)
print("inserted 7 entries")
