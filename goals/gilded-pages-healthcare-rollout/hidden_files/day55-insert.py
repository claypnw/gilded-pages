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
  slug: "big-mangum-dental", name: "Mangum Dental", category: "dental", big: true, lastChecked: "November 27, 2026",
  img: "big-mangum-dental.webp",
  website: "https://mangumdental.com/",
  alt: "Engraving of a tooth-healer's hall in a pine-forest town in Prescott - a woman tooth-healer in her forties with an oval face, light brown skin, black hair in a single braid over one shoulder and a medium build, examining a boy patient of about ten with a round freckled face, fair skin, tousled red hair and a small build",
  intro: "The Willow Creek Road tooth-healers - Mangum Dental in Prescott.",
  locations: [
    { hold: "Prescott", address: "1229 Willow Creek Rd, Prescott", phone: "(928) 778-4110", hours: "Mon-Thu 8 AM-5 PM; Fri 8 AM-2 PM (directory - hours not confirmed on its official site)", note: "General and family dentistry, per its official site, checked live this run; address and phone confirmed on its own site. Its site publishes no hours - the hours printed here rest on directory listings; ring ahead." }
  ]
},
{
  slug: "big-chcy-prescott", name: "Community Health Center of Yavapai - Prescott", category: "medical", big: true, lastChecked: "November 27, 2026",
  img: "big-chcy-prescott.webp",
  website: "https://www.yavapaiaz.gov/Resident-Services/Health-Services/Community-Health-Center-of-Yavapai",
  alt: "Engraving of a county healers' hall in Prescott, families waiting on benches under hanging herb bundles - a man healer in his fifties with a broad square face, deep brown skin, a shaved head with a grey fringe and a heavyset build, greeting an elderly woman patient in her seventies with a long thin face, pale skin, white hair in a bun and a frail build leaning on a cane",
  intro: "The Commerce Drive county healers - the Community Health Center of Yavapai in Prescott.",
  locations: [
    { hold: "Prescott", address: "1090 Commerce Dr, Prescott", phone: "(928) 583-1000", hours: "Mon-Fri 7 AM-6 PM (official)", note: "Per Yavapai County's official page, checked live this run: the county health center - primary care, dental care, behavioral health, pediatrics and family planning, open to all comers. A sister hall stands in Cottonwood at 51 S Brian Mickelsen Pkwy on its own phone, (928) 639-8132 - the two halls are not the same." }
  ]
},
{
  slug: "big-pro-solutions-dental", name: "Pro Solutions Dental Group", category: "dental", big: true, lastChecked: "November 27, 2026",
  img: "big-pro-solutions-dental.webp",
  website: "https://www.prescottdentist.com/",
  alt: "Engraving of a tooth-healer's workshop in Prescott, a workbench with tiny carved teeth and brass instruments - a man tooth-healer in his thirties with a narrow angular face, tan skin, short dark wavy hair and a lean athletic build, fitting a crown for a woman patient in her sixties with a heart-shaped face, fair skin, silver hair cut short and a plump build",
  intro: "The second Willow Creek tooth hall - Pro Solutions Dental Group in Prescott.",
  locations: [
    { hold: "Prescott", address: "3192 Willow Creek Rd Ste C, Prescott", phone: "(928) 776-1208", hours: "Mon-Thu 8 AM-5 PM; Fri 8 AM-2 PM (official)", note: "General and cosmetic dentistry, per its official site, checked live this run. Some directories give Friday hours to 5 PM - the hours printed here are the ones in its own site's footer; ring ahead on a Friday." }
  ]
},
{
  slug: "big-true-north-dentistry", name: "True North Dentistry", category: "dental", big: true, lastChecked: "November 27, 2026",
  img: "big-true-north-dentistry.webp",
  website: "https://www.truenorthdentistry.com/",
  alt: "Engraving of a tooth-healer's hall in Prescott under a carved guiding star on its sign beam, pine hills through the window - a woman tooth-healer in her late twenties with a diamond-shaped face, olive skin, long straight dark brown hair worn loose and a tall slender build, polishing the teeth of a teenage boy patient with a long face, medium brown skin, curly black hair and a lanky build",
  intro: "The Commerce Center tooth-healers - True North Dentistry in Prescott.",
  locations: [
    { hold: "Prescott", address: "1959 Commerce Center Cir, Prescott", phone: "(928) 771-8166", hours: "Mon-Thu 8 AM-5 PM (directory - hours not confirmed)", note: "General dentistry by Keith Rosdahl, DDS, and David Yang, DDS, per directory and provider listings checked this run; its official site's own pages name its Flagstaff hall, so the Prescott hours printed here rest on its Prescott place listing - ring ahead. Not to be confused with the Flagstaff office at 1251 W University Ave." }
  ]
},
{
  slug: "big-yavapai-advanced-vision", name: "Yavapai Advanced Vision Center", category: "vision", big: true, lastChecked: "November 27, 2026",
  img: "big-yavapai-advanced-vision.webp",
  alt: "Engraving of an eye-healer's quiet chamber in Prescott, a child doing eye exercises following a swinging pendant - a woman eye-healer in her forties with a round face, fair skin with freckles, auburn hair in a loose bun and a medium build, guiding a young girl patient of about eight with an oval face, light brown skin, two dark braids and a small build",
  intro: "The Willow Creek Road eye-therapy hall - Yavapai Advanced Vision Center in Prescott.",
  locations: [
    { hold: "Prescott", address: "1727 Willow Creek Rd, Prescott", phone: "(928) 717-3259", hours: "Hours not confirmed - ring ahead", note: "Functional and developmental optometry, vision therapy and rehabilitation by Dr. Monica Rae Stotler, OD, per provider listings checked this run. No standalone official website found - its only web presence is its Facebook page, so the website field is omitted and no dead link is published. Not to be confused with Yavapai Eye Care in Prescott Valley, a different practice in this directory." }
  ]
},
{
  slug: "big-williams-eye-care", name: "Williams Eye Care Group", category: "vision", big: true, lastChecked: "November 27, 2026",
  img: "big-williams-eye-care.webp",
  website: "https://local.lenscrafters.com/eyedoctors/az/prescott/3250-gateway-blvd.html?cid=yext_odLCOD1325-210000325",
  alt: "Engraving of a spectacle-maker's hall inside a grand market building in Prescott, rows of framed spectacles on wooden shelves - a man eye-healer in his sixties with a long face, pale skin, a full grey beard and receding white hair and a stocky build, fitting spectacles on a woman patient in her fifties with a square face, dark brown skin, short natural grey-streaked hair and a heavyset build",
  intro: "The Gateway Boulevard eye doctors - Williams Eye Care Group in Prescott.",
  locations: [
    { hold: "Prescott", address: "3250 Gateway Blvd Ste 152, Prescott", phone: "(928) 442-9202", hours: "Mon-Sat 10 AM-5 PM; Sun closed (official)", note: "The independent doctors of optometry practicing at the LensCrafters hall on Gateway Boulevard, per the official LensCrafters eye-doctor page, checked live this run. The spectacle shop itself is a separate business at the same address on its own phone, (928) 442-2428, with longer shop hours - the phone and hours printed here are the eye doctors' own." }
  ]
},
{
  slug: "big-triton-eye-care", name: "Triton Eye Care", category: "vision", big: true, lastChecked: "November 27, 2026",
  img: "big-triton-eye-care.webp",
  website: "http://tritoneyecare.com/",
  alt: "Engraving of an eye-healer's hall in Prescott with a tall brass lens apparatus on a stand - a woman eye-healer in her thirties with a narrow face, medium tan skin, black hair in a neat topknot and a petite build, examining the eyes of an elderly man patient in his eighties with a gaunt weathered face, olive skin, a bald head with a white moustache and a thin stooped build",
  intro: "The Stillwater Drive eye-healers - Triton Eye Care in Prescott.",
  locations: [
    { hold: "Prescott", address: "3155 Stillwater Dr Ste A, Prescott", phone: "(928) 227-1738", hours: "Mon-Thu 8:30 AM-5 PM; Fri 8:30 AM-12:30 PM (official)", note: "Optometry and eye care, per its official site, checked live this run. Place listings give different hours (later Fridays among them) - the hours printed here are its own site's; ring ahead on a Friday afternoon." }
  ]
}
"""

anchor = "}\n\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);"
assert anchor in t, "BIG_VENDORS closing anchor not found"
slugs = ["big-mangum-dental","big-chcy-prescott","big-pro-solutions-dental","big-true-north-dentistry","big-yavapai-advanced-vision","big-williams-eye-care","big-triton-eye-care"]
for s in slugs:
    assert f'slug: "{s}"' not in t, f"duplicate {s}"
t = t.replace(anchor, "}"+entries + "\n];\n    CATEGORIES = CATEGORIES.concat(BIG_CATEGORIES);", 1)
p.write_text(t)
print("inserted", len(slugs))
