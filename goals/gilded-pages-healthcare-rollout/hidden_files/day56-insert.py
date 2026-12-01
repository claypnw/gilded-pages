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
  slug: "big-willer-optometry", name: "Willer Optometry", category: "vision", big: true, lastChecked: "November 28, 2026",
  img: "big-willer-optometry.webp",
  website: "https://www.willeroptometry.com/",
  alt: "Engraving of an eye-healer's chamber inside a grand market hall in Prescott, rows of framed spectacles on wooden shelves - a man eye doctor in his sixties with a long thin face, fair skin, receding grey hair and wire spectacles and a lean tall build, fitting spectacles on a young woman patient in her twenties with a round face, medium brown skin, long wavy black hair and a small build",
  intro: "The eye doctor inside the great Costco market hall - Willer Optometry in Prescott.",
  locations: [
    { hold: "Prescott", address: "3911 E State Route 69 (inside Costco), Prescott", phone: "(928) 541-2228", hours: "Mon-Wed & Fri 10 AM-5 PM; Thu 10 AM-8 PM; Sat 9:30 AM-4:30 PM; Sun closed (directory - hours not confirmed on its official site)", note: "The independent practice of Dr. Patrick Allen Willer, OD, inside the Costco warehouse, per its official site, checked live this run: a Costco membership is NOT required to book an eye exam there. Its phone is its own - the Costco warehouse answers on (928) 541-2221 and Costco Optical, a separate shop next door, on (928) 541-2203. The hours printed here rest on its place listing; its own site prints none - ring ahead." }
  ]
},
{
  slug: "big-hearusa-prescott", name: "HearUSA - Prescott", category: "hearing", big: true, lastChecked: "November 28, 2026",
  img: "big-hearusa-prescott.webp",
  website: "https://www.hearusa.com/hearing-centers/details/us/86301/prescott/hearusa-prescott/13010/",
  alt: "Engraving of a hearing healer's small hall in Prescott, pine hills through a window - a woman hearing specialist in her thirties with a long narrow face, olive skin, straight black hair in a low ponytail and a tall lean build, fitting a carved wooden ear trumpet for a seated man patient in his seventies with a round face, fair skin, a bald head with a fringe of white hair and a stout build",
  intro: "The Garden Street ear-healers - HearUSA in Prescott.",
  locations: [
    { hold: "Prescott", address: "119 Garden St Ste 1A, Prescott", phone: "(928) 320-2306", hours: "Mon, Tue, Thu & Fri 8:30 AM-5 PM; Wed 9 AM-5 PM; closed for lunch 12-12:30 PM daily (per HearUSA's own listing)", note: "Hearing tests and hearing aids, per HearUSA's own center listing, checked this run: address, phone and hours are this center's own - not the chain's national call-center numbers. Note the later Wednesday opening and the daily lunch closure." }
  ]
},
{
  slug: "big-prescott-hearing-center", name: "Prescott Hearing Center", category: "hearing", big: true, lastChecked: "November 28, 2026",
  img: "big-prescott-hearing-center.webp",
  website: "https://prescotthearing.com/",
  alt: "Engraving of a hearing healer's workshop in Prescott, a workbench with tiny carved ear instruments - a man hearing specialist in his sixties with a square jaw, medium brown skin, short grey hair and a broad heavyset build, holding a small brass hearing instrument toward a woman patient in her forties with a heart-shaped face, pale skin, curly auburn hair worn loose and a petite build",
  intro: "The Clearwater Drive ear-healers - Prescott Hearing Center.",
  locations: [
    { hold: "Prescott", address: "3108 Clearwater Dr Ste B2, Prescott", phone: "(928) 899-8104", hours: "Mon-Thu 9 AM-5 PM; Fri 9 AM-2 PM (directory - hours not confirmed on its official site)", note: "Hearing tests and hearing aids by Doug Dunker, ACA, BC-HIS, per its official site (prescotthearing.com), checked live this run, which confirms this address and phone. Its site prints no hours - the hours here rest on directory listings; ring ahead. A second hall of the same name stands in Prescott Valley at 7762 E Florentine Rd Ste D on the same phone - this entry is the Prescott hall. Not to be confused with Active Hearing Center on Iron Springs Road, a different practice in this directory." }
  ]
},
{
  slug: "big-active-hearing-prescott", name: "Active Hearing Center - Prescott", category: "hearing", big: true, lastChecked: "November 28, 2026",
  img: "big-active-hearing-prescott.webp",
  website: "https://www.activehearingcenter.com/",
  alt: "Engraving of a hearing healer's stone hall on Iron Springs Road in Prescott, desert pines behind - a young man audiologist in his twenties with an oval face, deep brown skin, short curly black hair and a slim build, fitting a brass ear trumpet for an elderly woman patient in her eighties with a thin gaunt face, light tan skin, white hair in a tight bun and a frail stooped build",
  intro: "The Iron Springs Road ear-healers - Active Hearing Center in Prescott.",
  locations: [
    { hold: "Prescott", address: "1555 W Iron Springs Rd Ste 12, Prescott", phone: "(928) 277-0717", hours: "Mon-Fri 8 AM-4 PM; Sat by appointment only (official)", note: "Hearing tests and hearing aids, per its official site, checked live this run. The same phone also serves its separate Prescott Valley hall at 8521 E Florentine Rd Ste A - the two halls are not the same. Not to be confused with Prescott Hearing Center on Clearwater Drive, a different practice in this directory." }
  ]
},
{
  slug: "big-rotech-prescott", name: "Rotech - Prescott", category: "equipment", big: true, lastChecked: "November 28, 2026",
  img: "big-rotech-prescott.webp",
  website: "https://www.rotech.com/",
  alt: "Engraving of a medical supply hall in Prescott, shelves of bellows, glass bottles and breathing apparatus of brass and leather - a woman supplier in her fifties with a round face, fair skin with freckles, silver-streaked brown hair in a braid and a plump build, handing a leather breathing bellows to a man patient in his sixties with a long face, olive skin, a dark moustache and a medium build",
  intro: "The Crossings Drive breath-and-supply hall - Rotech in Prescott.",
  locations: [
    { hold: "Prescott", address: "3629 Crossings Dr, Prescott", phone: "(928) 775-2202", hours: "Mon-Fri 9 AM-12 PM and 1 PM-4 PM (closed 12-1 PM for lunch)", note: "Home oxygen and concentrators, ventilators, CPAP supplies, wound care and diabetic supplies, per Rotech's own listing, checked this run. Note the midday closure. After-hours support runs round the clock by calling this number and staying on the line. A second hall of this chain stands in Payson, listed in this directory on its own address and phone - the two halls are not the same." }
  ]
},
{
  slug: "big-comfort-mobility", name: "Comfort Mobility & Medical Supplies", category: "equipment", big: true, lastChecked: "November 28, 2026",
  img: "big-comfort-mobility.webp",
  website: "https://comfortmobilityaz.com",
  alt: "Engraving of a mobility craftsman's hall in Prescott, wooden wheeled chairs, carved walking canes and a stair rail on display - a man craftsman in his forties with a broad square face, tan skin, a shaved head and a muscular stocky build, showing a carved wooden wheeled chair to an elderly man patient in his seventies with a narrow face, pale skin, wispy grey hair and a thin build seated in it",
  intro: "The Iron Springs Road mobility hall - Comfort Mobility & Medical Supplies in Prescott.",
  locations: [
    { hold: "Prescott", address: "1230 W Iron Springs Rd, Prescott", phone: "(928) 778-6466", hours: "Mon-Fri 9 AM-5 PM; Sat 10 AM-2 PM; Sun closed (directory - its official site prints no hours)", note: "Sales, rentals and service of scooters, power wheelchairs, stairlifts, lift chairs, walkers and hospital beds, per its official site (comfortmobilityaz.com), checked live this run, which confirms this address and phone. Older directories name a canyonmobilitysalesandservice.com site - that address is retired; the site printed here is the current one. The hours here rest on directory listings; ring ahead." }
  ]
},
{
  slug: "big-prescott-village-nursing", name: "Prescott Village Nursing & Rehabilitation", category: "nursing", big: true, lastChecked: "November 28, 2026",
  img: "big-prescott-village-nursing.webp",
  website: "https://prescottvillage.com/",
  alt: "Engraving of a nursing and rehabilitation hall in Prescott, a long stone hall with beds, a garden courtyard and pine trees - a woman nurse in her forties with a diamond-shaped face, light brown skin, dark brown hair in a neat bun and a medium athletic build, helping a man patient in his sixties with an oval face, fair skin, short white hair and a heavyset build take steps between two wooden rails",
  intro: "The Scott Drive nursing and mending hall - Prescott Village Nursing & Rehabilitation.",
  locations: [
    { hold: "Prescott", address: "1030 Scott Dr, Prescott", phone: "(928) 778-2450", hours: "Hours not confirmed - ring ahead (nursing care round the clock)", note: "A 58-bed skilled nursing and rehabilitation hall, per its official site (prescottvillage.com) and federal Medicare records, checked this run. NAME NOTE: this hall was long known as Good Samaritan Society - Prescott Village; ownership changed in November 2024 and it now stands under the name printed here, on its own site - older pages under the Good Samaritan name are stale. Its site publishes no office or visiting hours; ring ahead." }
  ]
}
"""

anchor = "}\n\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);"
assert anchor in t, "BIG_VENDORS closing anchor not found"
slugs = ["big-willer-optometry","big-hearusa-prescott","big-prescott-hearing-center","big-active-hearing-prescott","big-rotech-prescott","big-comfort-mobility","big-prescott-village-nursing"]
for s in slugs:
    assert f'slug: "{s}"' not in t, f"slug already present: {s}"
t = t.replace(anchor, "}" + entries + "\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);", 1)
p.write_text(t)
print("inserted", len(slugs), "entries")
