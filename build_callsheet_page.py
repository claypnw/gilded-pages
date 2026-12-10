#!/usr/bin/env python3
# ITIL standard pass, 2026-12-09: input, abend, verwrite, size, report
"""Build the healthcare call sheet's data file and standing page.

The call sheet stood as a PDF inside the Gilded Pages site's pile.
By Clay's order (2026-12-09) it becomes a web page: the standing page
healthcare-call-sheet.html reads healthcare-call-sheet-data.json when
it opens (the prop-page shape), and the data stands in the same
repository, where it can be changed as needed. This program is the
build gate for the pair: it reads the sheet's source (the HTML the
PDF was made from, standing in the rollout goal's own files, read
against the PDF itself), takes every row in the sheet's own order,
checks the rows (counts come from the records themselves), and writes
the data file and the standing page. No key stands in this file; the
publishing road's key rests in the connector store, as always.

Steps (the abend step-weighing rule, Clay, 2026-11-29): each step names
what it needs from the steps before it. A step that does not need a
failed step's output still runs; a step that does need it is skipped,
not run. The report step does not need any step's output — it runs on
every road and names what ran and what was skipped.

  read the source    needs nothing
  check the rows     needs the read
  write the files    needs the check
  read back          needs the write
  report             does not need any step's output; always runs
"""

import argparse
import hashlib
import json
import os
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, os.path.expanduser("~/workspace/batch"))
from shared_error import report_error

PROGRAM = "build_callsheet_page.py"
SOURCE = Path.home() / "workspace" / "goals" / \
    "gilded-pages-healthcare-rollout" / "hidden_files" / \
    "healthcare-call-sheet-2026-11-06.html"
SIZE_LINE = 25 * 1024 * 1024
FLOOD_LINE = "The ledger can't be reached just now — a flash flood " \
             "blocks the road ahead. Try again in a little while."

STEP_NEEDS = {
    "read the source": [],
    "check the rows": ["read the source"],
    "write the files": ["check the rows"],
    "read back": ["write the files"],
    "report": [],
}


def step_should_run(step, failed):
    blockers = [n for n in STEP_NEEDS.get(step, []) if n in failed]
    if blockers:
        print("STEP SKIPPED: " + step + " — needs " +
              ", ".join(blockers) + ", which failed")
        return False
    return True


class SheetParser(HTMLParser):
    """Take the sheet's parts out of its source, in the sheet's own
    order: title, dateline, top note, then each section — table rows
    for the call sections, list items for the settled section — and
    the source line at the foot."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.dateline = ""
        self.topnote_html = ""
        self.sections = []
        self.foot = ""
        self._mode = None          # h1 | dateline | topnote | h2 | foot
        self._buf = []
        self._section = None
        self._in_table = False
        self._row = None
        self._cell = None
        self._cell_class = ""
        self._in_list = False
        self._item = None
        self._intro = None

    def _text(self):
        return "".join(self._buf).strip()

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class", "")
        if tag == "h1":
            self._mode, self._buf = "h1", []
        elif tag == "div" and cls == "dateline":
            self._mode, self._buf = "dateline", []
        elif tag == "div" and cls == "topnote":
            self._mode, self._buf = "topnote", []
        elif tag == "div" and cls == "foot":
            self._mode, self._buf = "foot", []
        elif tag == "h2":
            self._mode, self._buf = "h2", []
        elif self._mode in ("topnote",) or self._cell is not None \
                or self._item is not None:
            # keep inner markup for the cells and items that carry it
            if tag == "br":
                (self._cell if self._cell is not None else
                 self._item if self._item is not None else
                 self._buf).append("<br>")
            else:
                target = self._cell if self._cell is not None else \
                    self._item if self._item is not None else self._buf
                target.append("<" + tag +
                              (' class="' + cls + '"' if cls else "") + ">")
        if tag == "table":
            self._in_table = True
        elif tag == "tr" and self._in_table:
            self._row = []
        elif tag == "td" and self._row is not None:
            self._cell, self._cell_class = [], cls
        elif tag == "ul" and cls == "settled":
            self._in_list = True
        elif tag == "li" and self._in_list:
            self._item = []
        elif tag == "p" and cls == "small" and self._section is not None \
                and self._section.get("kind") is None:
            self._intro = []

    def handle_endtag(self, tag):
        if tag == "h1" and self._mode == "h1":
            self.title, self._mode = self._text(), None
        elif tag == "div" and self._mode == "dateline":
            self.dateline, self._mode = self._text(), None
        elif tag == "div" and self._mode == "topnote":
            self.topnote_html = "".join(self._buf).strip()
            self._mode = None
        elif tag == "div" and self._mode == "foot":
            self.foot, self._mode = self._text(), None
        elif tag == "h2" and self._mode == "h2":
            self._section = {"heading": self._text()}
            self.sections.append(self._section)
            self._mode = None
        elif tag == "td" and self._cell is not None:
            self._row.append(("".join(self._cell).strip(),
                              self._cell_class))
            self._cell = None
        elif tag == "tr" and self._row is not None:
            if self._row:  # the header row carries no td cells
                cells = self._row
                self._section.setdefault("rows", []).append({
                    "mark": cells[0][0],
                    "business": cells[1][0],
                    "town": cells[2][0],
                    "phone_html": cells[3][0],
                    "fact_html": cells[4][0],
                })
                self._section["kind"] = "table"
            self._row = None
        elif tag == "table":
            self._in_table = False
        elif tag == "li" and self._item is not None:
            self._section.setdefault("items", []).append(
                "".join(self._item).strip())
            self._section["kind"] = "list"
            self._item = None
        elif tag == "ul":
            self._in_list = False
        elif tag == "p" and self._intro is not None:
            self._section["intro"] = "".join(self._intro).strip()
            self._intro = None
        elif self._cell is not None or self._item is not None:
            target = self._cell if self._cell is not None else self._item
            target.append("</" + tag + ">")
        elif self._mode == "topnote":
            self._buf.append("</" + tag + ">")

    def handle_data(self, data):
        if self._cell is not None:
            self._cell.append(data)
        elif self._item is not None:
            self._item.append(data)
        elif self._intro is not None:
            self._intro.append(data)
        elif self._mode is not None:
            self._buf.append(data)


LAST_COLUMNS = {
    "Call these seven": "The one fact the call must settle",
    "Held on the admin's order — no call until he says so":
        "Where it stands",
}


def step_read(source_path):
    if not os.path.exists(source_path):
        raise FileNotFoundError("the sheet's source does not stand: "
                                + str(source_path))
    raw = Path(source_path).read_bytes()
    parser = SheetParser()
    parser.feed(raw.decode("utf-8"))
    data = {
        "title": parser.title,
        "dateline": parser.dateline,
        "topnote_html": parser.topnote_html,
        "sections": parser.sections,
        "foot": parser.foot,
    }
    for section in data["sections"]:
        if section.get("kind") == "table":
            section["last_column"] = LAST_COLUMNS.get(
                section["heading"], "")
    return data, hashlib.sha256(raw).hexdigest()


def step_check(data):
    """Counts come from the records themselves: every section's rows
    are counted as they stand, every business name must stand, and the
    sheet's parts must all be present."""
    problems = []
    if not data["title"]:
        problems.append("the title does not stand")
    if not data["dateline"]:
        problems.append("the dateline does not stand")
    if not data["topnote_html"]:
        problems.append("the top note does not stand")
    if not data["foot"]:
        problems.append("the source line does not stand")
    if len(data["sections"]) != 3:
        problems.append("the sections do not stand three in number: "
                        + str(len(data["sections"])))
    counts = {"call_rows": 0, "held_rows": 0, "settled_items": 0}
    for section in data["sections"]:
        if section.get("kind") == "table":
            for row in section["rows"]:
                if not row["business"]:
                    problems.append("a call row lacks its business name")
                if not row["fact_html"]:
                    problems.append("a call row lacks its fact: "
                                    + row["business"])
            if section["heading"].startswith("Call these"):
                counts["call_rows"] = len(section["rows"])
            else:
                counts["held_rows"] = len(section["rows"])
        elif section.get("kind") == "list":
            counts["settled_items"] = len(section["items"])
            if not section.get("intro"):
                problems.append("the settled section lacks its lead line")
            for item in section["items"]:
                if not item:
                    problems.append("a settled item stands empty")
    counts["rows"] = counts["call_rows"] + counts["held_rows"] \
        + counts["settled_items"]
    if counts["rows"] == 0:
        problems.append("no rows stand in the sheet at all")
    if problems:
        raise ValueError("; ".join(sorted(set(problems))))
    data["counts"] = counts
    return counts


PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>__TITLE__</title>
<style>
  body { font-family: Georgia, "Times New Roman", serif; color: #1a1a1a; font-size: 12pt; line-height: 1.35; margin: 24px; }
  h1 { font-size: 18pt; margin: 0 0 2pt 0; }
  h2 { font-size: 13.5pt; margin: 16pt 0 6pt 0; border-bottom: 1.5px solid #444; padding-bottom: 2pt; }
  .dateline { font-size: 10.5pt; color: #444; margin-bottom: 10pt; }
  .topnote { background: #f3efe6; border: 1px solid #b8ab8a; padding: 8pt 10pt; margin-bottom: 6pt; }
  table { border-collapse: collapse; width: 100%; }
  th, td { border: 1px solid #888; padding: 5pt 6pt; vertical-align: top; text-align: left; }
  th { background: #e9e4d8; font-size: 10.5pt; }
  td.box { text-align: center; font-size: 14pt; width: 22pt; }
  td.phone { white-space: nowrap; font-size: 11pt; }
  td.biz { font-weight: bold; }
  .small { font-size: 10pt; color: #333; }
  ul.settled { margin: 4pt 0 0 14pt; padding: 0; }
  ul.settled li { margin-bottom: 3pt; }
  .foot { margin-top: 14pt; font-size: 9.5pt; color: #555; border-top: 1px solid #bbb; padding-top: 5pt; }
  .count { font-size: 10pt; color: #444; margin-top: 10pt; }
  .flood { background: #f3efe6; border: 1px solid #b8ab8a; padding: 10pt 12pt; font-size: 12pt; }
</style>
</head>
<body>
<div id="sheet"><p>Reading the call sheet…</p></div>
<script>
var FLOOD = "__FLOOD__";
var BATCH = 50;
function el(tag, cls, text) {
  var e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text != null) e.textContent = text;
  return e;
}
var landedRows = 0;
function render(data) {
  landedRows = 0;
  var root = document.getElementById("sheet");
  root.innerHTML = "";
  root.appendChild(el("h1", null, data.title));
  root.appendChild(el("div", "dateline", data.dateline));
  var note = el("div", "topnote");
  note.innerHTML = data.topnote_html;
  root.appendChild(note);
  var units = [];
  data.sections.forEach(function (section) {
    units.push(function () {
      root.appendChild(el("h2", null, section.heading));
    });
    if (section.kind === "table") {
      var table = el("table");
      var head = el("tr");
      ["", "Business", "Town", "Phone", section.last_column].forEach(
        function (name) { head.appendChild(el("th", null, name)); });
      table.appendChild(head);
      units.push(function () { root.appendChild(table); });
      section.rows.forEach(function (row) {
        units.push(function () {
          landedRows++;
          var tr = el("tr");
          tr.appendChild(el("td", "box", row.mark));
          tr.appendChild(el("td", "biz", row.business));
          tr.appendChild(el("td", null, row.town));
          var phone = el("td", "phone");
          phone.innerHTML = row.phone_html;
          tr.appendChild(phone);
          var fact = el("td");
          fact.innerHTML = row.fact_html;
          tr.appendChild(fact);
          table.appendChild(tr);
        });
      });
    } else {
      if (section.intro) {
        units.push(function () {
          root.appendChild(el("p", "small", section.intro));
        });
      }
      var list = el("ul", "settled");
      units.push(function () { root.appendChild(list); });
      section.items.forEach(function (item) {
        units.push(function () {
          landedRows++;
          var li = el("li");
          li.innerHTML = item;
          list.appendChild(li);
        });
      });
    }
  });
  var foot = el("div", "foot", data.foot);
  units.push(function () { root.appendChild(foot); });
  var total = data.counts.rows;
  var shown = el("div", "count", "");
  root.appendChild(shown);
  var i = 0;
  function land() {
    var end = Math.min(i + BATCH, units.length);
    for (; i < end; i++) { units[i](); }
    shown.textContent = "Showing " + landedRows + " of " + total + " rows";
    if (i < units.length) { setTimeout(land, 30); }
  }
  land();
}
fetch("healthcare-call-sheet-data.json")
  .then(function (r) {
    if (!r.ok) { throw new Error("the data file did not answer"); }
    return r.json();
  })
  .then(render)
  .catch(function () {
    var root = document.getElementById("sheet");
    root.innerHTML = "";
    root.appendChild(el("p", "flood", FLOOD));
  });
</script>
</body>
</html>
"""


def step_write(data, source_path, expected_sha, out_dir):
    """Version-checked write: the source is read again and its sha256
    compared with the expected_sha taken at the first read; if the
    source changed while this run worked, the write does not happen."""
    now_sha = hashlib.sha256(Path(source_path).read_bytes()).hexdigest()
    if now_sha != expected_sha:
        raise ValueError("the source changed during the run; "
                         "the write is held")
    data_text = json.dumps(data, ensure_ascii=False, indent=1)
    page_text = PAGE_TEMPLATE.replace("__TITLE__", data["title"]) \
        .replace("__FLOOD__", FLOOD_LINE)
    if FLOOD_LINE not in page_text:
        raise ValueError("the standing page lacks the failed-read line")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "healthcare-call-sheet-data.json").write_text(
        data_text, encoding="utf-8")
    (out / "healthcare-call-sheet.html").write_text(
        page_text, encoding="utf-8")
    return data_text, page_text


def step_readback(out_dir, data_text, page_text):
    out = Path(out_dir)
    raw = (out / "healthcare-call-sheet-data.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != \
            hashlib.sha256(data_text.encode("utf-8")).hexdigest():
        raise ValueError("the data read-back does not match the build")
    page_raw = (out / "healthcare-call-sheet.html").read_bytes()
    if hashlib.sha256(page_raw).hexdigest() != \
            hashlib.sha256(page_text.encode("utf-8")).hexdigest():
        raise ValueError("the page read-back does not match the build")
    back = json.loads(raw.decode("utf-8"))
    rows = sum(len(s.get("rows", [])) + len(s.get("items", []))
               for s in back["sections"])
    if rows != back["counts"]["rows"]:
        raise ValueError("the read-back rows disagree with the counts")
    size = os.path.getsize(out / "healthcare-call-sheet-data.json")
    if size >= SIZE_LINE:
        parts = []
        n = (len(raw) + SIZE_LINE - 1) // SIZE_LINE
        for i in range(n):
            part = str(out / "healthcare-call-sheet-data.json") \
                + "-part" + str(i + 1)
            Path(part).write_bytes(raw[i * SIZE_LINE:(i + 1) * SIZE_LINE])
            parts.append(part)
        print("the data file stands over the size line; split into "
              "chunk parts: " + str(len(parts)))
    return size


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", default=str(SOURCE))
    ap.add_argument("--out-dir", default="")
    args = ap.parse_args()

    failed = []
    ran = []
    data = None
    expected_sha = None
    counts = None
    built = None
    size = None
    verdict = "FAIL"

    if step_should_run("read the source", failed):
        try:
            data, expected_sha = step_read(args.source)
            ran.append("read the source")
        except Exception as err:
            failed.append("read the source")
            report_error(program=PROGRAM, step="read the source",
                         error=err, kind="unforeseen")

    if data is not None and step_should_run("check the rows", failed):
        try:
            counts = step_check(data)
            ran.append("check the rows")
        except Exception as err:
            failed.append("check the rows")
            report_error(program=PROGRAM, step="check the rows",
                         error=err, kind="unforeseen")

    if step_should_run("write the files", failed):
        try:
            if not args.out_dir:
                raise ValueError("no placement folder was given")
            built = step_write(data, args.source, expected_sha,
                               args.out_dir)
            ran.append("write the files")
        except Exception as err:
            failed.append("write the files")
            report_error(program=PROGRAM, step="write the files",
                         error=err, kind="unforeseen")

    if built is not None and step_should_run("read back", failed):
        try:
            size = step_readback(args.out_dir, built[0], built[1])
            ran.append("read back")
        except Exception as err:
            failed.append("read back")
            report_error(program=PROGRAM, step="read back",
                         error=err, kind="unforeseen")

    # The report step does not need any step's output; it always runs.
    if counts is not None:
        print("call rows: " + str(counts["call_rows"]))
        print("held rows: " + str(counts["held_rows"]))
        print("settled items: " + str(counts["settled_items"]))
        print("rows in all: " + str(counts["rows"]))
    if size is not None:
        print("data file bytes: " + str(size))
    print("steps ran: " + (", ".join(ran) if ran else "none"))
    if not failed and counts is not None and size is not None:
        verdict = "PASS"
    print("VERDICT: " + verdict)
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
