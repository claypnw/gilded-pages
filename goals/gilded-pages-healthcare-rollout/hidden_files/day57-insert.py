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
  slug: "big-granite-creek-rehab", name: "Granite Creek Health and Rehabilitation Center", category: "nursing", big: true, lastChecked: "November 29, 2026",
  img: "big-granite-creek-rehab.webp",
  website: "http://www.granitecreekrehab.com/",
  alt: "Engraving of a stone nursing and rehabilitation hall in Prescott, pine hills behind - an elderly woman healer in her eighties with a long silver braid, deeply lined round face and a slight stooped build, guiding a tall broad-shouldered man in his fifties with short dark hair and a square jaw through walking exercises between wooden rails",
  intro: "The Scott Drive mending hall - Granite Creek Health and Rehabilitation Center in Prescott.",
  locations: [
    { hold: "Prescott", address: "1045 Scott Dr, Prescott", phone: "(928) 778-9603", hours: "Hours not confirmed - ring ahead (nursing care round the clock)", note: "A 128-bed skilled nursing and rehabilitation hall with in-house physical, occupational and speech therapy, per its official site and federal Medicare records, checked this run. Its site publishes no visiting hours; ring ahead. It stands a short walk from Prescott Village Nursing & Rehabilitation on the same street - the two halls are not the same." }
  ]
},
{
  slug: "big-haven-health-prescott", name: "Haven Health Prescott", category: "nursing", big: true, lastChecked: "November 29, 2026",
  img: "big-haven-health-prescott.webp",
  website: "https://www.havenhealthaz.com/locations/prescott/",
  alt: "Engraving of a stone skilled-nursing hall in Prescott with a garden courtyard - a young woman nurse in her twenties with curly red hair, a freckled oval face and a petite build, pushing a wheelchair carrying a cheerful elderly man in his seventies with a bald head, a long white beard and a heavy build",
  intro: "The Dougherty Street nursing hall - Haven Health Prescott.",
  locations: [
    { hold: "Prescott", address: "864 Dougherty St, Prescott", phone: "(928) 778-9667", hours: "Open 24 hours (official)", note: "Skilled nursing, therapy and memory care, per Haven Health's own site, checked live this run, which gives this address and phone for the nursing hall. ADDRESS AND PHONE NOTE: the same name also stands on an assisted-living hall at 860 Dougherty St on (928) 778-9777 - a different building; the pair printed here is the nursing hall's own. This hall was formerly Prescott Nursing and Rehabilitation Center." }
  ]
},
{
  slug: "big-silver-sands-recovery", name: "Silver Sands Recovery", category: "mental", big: true, lastChecked: "November 29, 2026",
  img: "big-silver-sands-recovery.webp",
  website: "https://silversandsrecovery.com/",
  alt: "Engraving of a quiet recovery hall among pines in Prescott at dawn - a middle-aged counselor woman in her forties with straight black hair cut at the shoulders, an angular face and a tall lean build, speaking with a young man in his late twenties with a shaved head, a gaunt face and a wiry build seated on a bench",
  intro: "The Crossings Drive recovery hall - Silver Sands Recovery in Prescott.",
  locations: [
    { hold: "Prescott", address: "3636 Crossings Dr Ste C, Prescott", phone: "(888) 845-9484", hours: "Open 24 hours (official)", note: "Detox, residential, partial-hospital, intensive outpatient and extended-care programs, with dual-diagnosis care, per its official site, checked live this run. Joint Commission accredited. Other numbers stand in directories; the number printed here is the one on its own site." }
  ]
},
{
  slug: "big-royal-life-seaglass", name: "Royal Life Centers at Seaglass", category: "mental", big: true, lastChecked: "November 29, 2026",
  img: "big-royal-life-seaglass.webp",
  website: "https://seaglassrecoveryarizona.com/",
  alt: "Engraving of a grand stone recovery house on a Prescott street with a sea-glass lantern over the door - a man healer in his sixties with wavy grey hair, a narrow face with a hooked nose and a medium build, welcoming a woman in her thirties with long blonde hair in a loose plait, a heart-shaped face and a sturdy build",
  intro: "The Gurley Street recovery house - Royal Life Centers at Seaglass in Prescott.",
  locations: [
    { hold: "Prescott", address: "707 W Gurley St, Prescott", phone: "(928) 910-8864", hours: "Open 24 hours (official)", note: "Residential addiction treatment with dual-diagnosis care, per its official site, checked live this run, which confirms this address. PHONE NOTE: its own site prints a central admissions line, 866-960-7593; the number printed here is the one listings give for this house itself - either reaches the house's keepers. Detox and intensive outpatient care stand at the operator's other Prescott halls." }
  ]
},
{
  slug: "big-viewpoint-dual-recovery", name: "Viewpoint Dual Recovery Center", category: "mental", big: true, lastChecked: "November 29, 2026",
  img: "big-viewpoint-dual-recovery.webp",
  website: "https://viewpointdualrecovery.com/",
  alt: "Engraving of a stone mind-healing hall on a hillside in Prescott - a woman mind-healer in her fifties with short grey-streaked dark hair, a long face and a slim build, holding a lantern, beside a bearded man patient in his forties with sandy hair tied back, a broad face and a stocky build",
  intro: "The Hillside Avenue mind-healing hall - Viewpoint Dual Recovery Center in Prescott.",
  locations: [
    { hold: "Prescott", address: "702 W Hillside Ave, Prescott", phone: "(928) 848-2358", hours: "Hours not confirmed - ring ahead", note: "Non-residential dual-diagnosis care for hard-to-treat depression, bipolar, schizophrenia and trauma with co-occurring substance use, per its official site, checked live this run; supportive housing nearby is staffed round the clock. PHONE NOTE: the number printed here is the first number on its own site; a toll-free line, (855) 746-3633, stands there too, and one directory's (833) 434-1822 could not be found on its site." }
  ]
},
{
  slug: "big-holdfast-recovery", name: "Holdfast Recovery", category: "mental", big: true, lastChecked: "November 29, 2026",
  img: "big-holdfast-recovery.webp",
  website: "https://www.holdfastrecovery.com/",
  alt: "Engraving of a timber recovery lodge on Iron Springs Road in Prescott, pine forest around - a young male counselor in his early thirties with dark curly hair, a round face and a muscular build, chopping firewood beside an older man in his sixties with thinning white hair, a thin face and a frail build seated on a stump",
  intro: "The Iron Springs Road recovery lodge - Holdfast Recovery in Prescott.",
  locations: [
    { hold: "Prescott", address: "1385 W Iron Springs Rd, Prescott", phone: "(928) 378-3599", hours: "Admissions round the clock (official); programs Mon-Fri", note: "A Christian addiction-treatment house for men - partial-hospital and intensive outpatient programs at this hall, per its official Prescott page, checked live this run. ADDRESS AND PHONE NOTE: older listings give 1579 W Gurley St and an (855) number; its own current page gives the address and phone printed here. Its residential hall stands at a different address in Prescott." }
  ]
},
{
  slug: "big-recovery-in-the-pines", name: "Recovery in the Pines", category: "mental", big: true, lastChecked: "November 29, 2026",
  img: "big-recovery-in-the-pines.webp",
  website: "https://www.recoveryinthepines.com/",
  alt: "Engraving of a small stone recovery house among tall pines in Prescott - a woman in her late thirties with dark skin, hair in tight braids, an oval face and an athletic build, carrying a basket of bread toward a man in his twenties with pale skin, long straight brown hair, a narrow face and a lanky build waiting at the door",
  intro: "The recovery house among the pines - Recovery in the Pines in Prescott.",
  locations: [
    { hold: "Prescott", address: "919 12th Pl Ste 13, Prescott", phone: "(928) 308-4311", hours: "Mon-Fri 8 AM-5 PM; closed weekends (directory)", note: "Long-term Christian discipleship recovery for men and women, residential and outpatient, per its official site, checked live this run. PHONE NOTE: its own site leads with a second number, (844) 762-3748; the number printed here is the direct local line directories and the federal treatment listing give for this house." }
  ]
}
"""

anchor = "}\n\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);"
assert anchor in t, "BIG_VENDORS closing anchor not found"
slugs = ["big-granite-creek-rehab","big-haven-health-prescott","big-silver-sands-recovery","big-royal-life-seaglass","big-viewpoint-dual-recovery","big-holdfast-recovery","big-recovery-in-the-pines"]
for s in slugs:
    assert f'slug: "{s}"' not in t, f"slug already present: {s}"
t = t.replace(anchor, "}" + entries + "\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);", 1)
p.write_text(t)
print("inserted", len(slugs), "entries")
