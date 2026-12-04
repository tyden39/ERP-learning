"""Build AI-friendly Markdown + JSONL docs.

Usage: python3 build-ai-docs.py <dir-with-pcf.json> <docs-dir> <catalog.xlsx>
pcf.json comes from parse-apqc-pcf-pdf.py.
"""
import json, pickle, re, sys, collections, pathlib, shutil

scratch, docs = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]

def clean(text):
    """Unwrap hard-wrapped text; keep paragraphs and bullet items."""
    if not text:
        return ""
    text = text.replace("\xa0", " ").replace("\r", "")
    out = []
    for para in re.split(r"\n\s*\n", text):
        lines, buf = [], ""
        for ln in para.split("\n"):
            s = ln.strip()
            if not s:
                continue
            if re.match(r"^([*\-•]|\d+[.)])\s+", s):
                if buf:
                    lines.append(buf)
                buf = "- " + re.sub(r"^[*\-•]\s+", "", s)
            else:
                buf = f"{buf} {s}" if buf else s
        if buf:
            lines.append(buf)
        if lines:
            out.append("\n".join(lines))
    return "\n\n".join(out).strip()

# Front matter of the PDF (pages 1-3), including the level definitions that exist only as an image.
INTRO = r"""# APQC PCF Cross-Industry v7.4 — introduction (source pages 1–3)

Verbatim text of the front matter of the source PDF (Version 7.4, August 2024). The level definitions come from the "PCF Levels Explained" graphic on page 3, transcribed from the image.

## Overview

APQC's Process Classification Framework® (PCF)–Cross-Industry is a taxonomy of cross-functional business processes intended to allow the objective comparison of organizational performance within and among organizations. The PCF was developed by APQC and its member companies as an open standard to facilitate improvement through process management and benchmarking, regardless of industry, size, or location. The PCF organizes operating and management processes into 13 enterprise-level categories, including process groups and more than 1,000 processes and associated activities. The PCF, its associated measures, and definitions are available for download at no charge at www.apqc.org/pcf.

The PCF is written in United States English language format.

## Category map (page 1)

Operating processes:

- 1.0 Develop Vision and Strategy
- 2.0 Develop and Manage Products and Services
- 3.0 Market and Sell Products and Services
- 4.0 Manage Supply Chain for Physical Products
- 5.0 Deliver Services
- 6.0 Manage Customer Service

Management and support services:

- 7.0 Develop and Manage Human Capital
- 8.0 Manage Information Technology (IT)
- 9.0 Manage Financial Resources
- 10.0 Acquire, Construct, and Manage Assets
- 11.0 Manage Enterprise Risk, Compliance, Remediation, and Resiliency
- 12.0 Manage External Relationships
- 13.0 Develop and Manage Business Capabilities

Note: the cover and table of contents say "5.0 Deliver Services", while the heading on page 13 says "5.0 Deliver Service (20025)". The data files use the page 13 heading.

## The framework for process improvement

Experience shows that the potential of benchmarking to drive dramatic improvement lies squarely in making out-of-the-box comparisons and searching for insights not typically found within intra-industry paradigms. To enable this beneficial benchmarking, the PCF serves as a high-level, industry-neutral enterprise process model that allows organizations to see their business processes from a cross-industry viewpoint. The cross-industry framework has experienced more than 30 years of creative use by thousands of organizations worldwide. The PCF provides the foundation for APQC's Open Standards Benchmarking® (OSB) database and the work of its advisory council of global industry leaders. Each version of the PCF will continue to be enhanced as the OSB database further develops definitions, processes, and measures. The PCF and associated measures and benchmarking surveys are available for download from the Open Standards Benchmarking web site at www.apqc.org/osb.

## History

The cross-industry Process Classification Framework was originally envisioned as a taxonomy of business processes and a common language through which APQC member organizations could benchmark their processes. The initial design involved APQC and more than 80 organizations with a strong interest in advancing the use of benchmarking in the United States and worldwide. Since its inception in 1992, the PCF has seen updates to most of its content. These updates keep the framework current with the ways that organizations do business around the world. In 2014, APQC worked to enhance the cross-industry PCF and updated a number of industry-specific process classification frameworks.

## Looking forward

The cross-industry and industry Process Classification Frameworks are evolving models, which APQC will continue to enhance and improve regularly. Thus, APQC encourages comments, suggestions, and more importantly, the sharing of insights from having applied the PCF within your organization. Share your suggestions and experiences with the PCF by e-mailing pcf_feedback@apqc.org.

## About APQC

APQC helps organizations work smarter, faster, and with greater confidence. It is the world's foremost authority in benchmarking, best practices, process and performance improvement, and knowledge management. APQC's unique structure as a member-based nonprofit makes it a differentiator in the marketplace. APQC partners with more than 1,000 member organizations worldwide in all industries. With more than 40 years of experience, APQC remains the world's leader in transforming organizations.

Contact (back cover): APQC, 123 North Post Oak Lane, Third Floor, Houston, Texas 77024-7797, USA · 800-776-9676 · +1-713-681-4020 · fax +1-713-681-8578 · pcf_feedback@apqc.org · www.apqc.org

## PCF levels explained (page 3 graphic)

| Level | Name | Definition | Example in the graphic |
|---|---|---|---|
| 1 | Category | Represents the highest level of process in the enterprise in general groupings such as manage customer service, supply chain, finance, and human capital. | 11.0 Manage Enterprise Risk, Compliance, Remediation and Resiliency (16437) |
| 2 | Process Group | Groups of processes that are part of executing a category. Examples include perform after sales repairs, procurement, accounts payable, recruit/source, and develop sales strategy. | 11.1 Manage Enterprise Risk (17060) |
| 3 | Process | A single process that may include elements related to variants and rework in addition to the core elements needed to accomplish the process. Examples include invoice customer and develop and manage IT security, privacy, and data protection. | 11.1.3 Manage Business Unit and Function Risk (17462) |
| 4 | Activity | A key step performed to execute a process. Examples include maintain chart of accounts and develop salary/compensation structure and plan. | 11.1.3.3 Develop Mitigation Plans for Risks (16458) |
| 5 | Task | An element of work that goes into executing an activity. They are generally much more fine-grained and may vary widely across industries. Examples include create a business case and obtain funding, and design recognition and reward approaches. | 11.1.3.3.1 Assess Adequacy of Insurance Coverage (18129) |

The graphic's examples are a real branch of the framework and match `pcf.jsonl` (11.0 > 11.1 > 11.1.3 > 11.1.3.3 > 11.1.3.3.1).

## Process element numbering scheme

The PCF identifies each process element using a unique 5-digit reference number following the name of the process element [i.e., (16437), (17060), (17462), (16458), (18129), shown in the above graphic]. This number will always refer to the conceptual definition of the process element. The actual process elements and actual definition may change, but conceptually the decomposition will remain consistent considering the entire scope of the PCF. A new 5-digit number will be assigned to a process element if its definition substantially changes.

## Copyright and attribution

©2024 APQC. ALL RIGHTS RESERVED. The Process Classification Framework is the copyrighted intellectual property of APQC. APQC encourages the wide distribution, discussion, and use of the PCF for classifying and defining organizational processes. Accordingly, APQC hereby grants you a perpetual, worldwide, royalty-free license to use, copy, publish, modify, and create derivative works of the PCF, provided that all copies of the PCF and any derivative works contain the following attribution:

APQC's Process Classification Framework® (PCF) is an open standard developed by APQC, a nonprofit that promotes benchmarking and best practices worldwide. The PCF is intended to facilitate organizational improvement through process management and benchmarking, regardless of industry, size, or geography. To download the full PCF or industry-specific versions of the PCF, as well as associated measures and benchmarking, please visit www.apqc.org/pcf.

Permission granted to photocopy for personal use.
"""

# ---------------- APQC PCF ----------------
pcf = json.load(open(scratch / "pcf.json"))
pcf_dir = docs / "apqc-pcf-cross-industry-v7.4"
shutil.rmtree(pcf_dir, ignore_errors=True)
pcf_dir.mkdir(parents=True)
by_code = {i["code"]: i for i in pcf}
with open(pcf_dir / "pcf.jsonl", "w") as f:
    for i in pcf:
        cat = i["code"].split(".")[0]
        parent = None if i["level"] == 1 else (cat + ".0" if i["level"] == 2 else i["code"].rsplit(".", 1)[0])
        path, p = [], parent
        while p:
            path.insert(0, by_code[p]["name"])
            q = by_code[p]
            p = None if q["level"] == 1 else (cat + ".0" if q["level"] == 2 else p.rsplit(".", 1)[0])
        rec = {"code": i["code"], "pcf_id": i["pcf_id"], "name": i["name"], "level": i["level"],
               "level_name": ["Category", "Process Group", "Process", "Activity", "Task"][i["level"] - 1],
               "parent_code": parent, "category": cat + ".0", "path": " > ".join(path + [i["name"]])}
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

cats = [i for i in pcf if i["level"] == 1]
for c in cats:
    n = c["code"].split(".")[0]
    fn = f"{int(n):02d}-{slug(c['name'])}.md"
    c["file"] = fn
    lines = [f"# {c['code']} {c['name']} (PCF ID {c['pcf_id']})", "",
             "Source: APQC Process Classification Framework (PCF) Cross-Industry v7.4 (Aug 2024).",
             "Format: `code` name `[PCF ID]`. Indentation = hierarchy (Process Group > Process > Activity > Task).", ""]
    for i in pcf:
        if i["level"] == 1 or i["code"].split(".")[0] != n:
            continue
        if i["level"] == 2:
            lines += ["", f"## {i['code']} {i['name']} [{i['pcf_id']}]", ""]
        else:
            lines.append("  " * (i["level"] - 3) + f"- `{i['code']}` {i['name']} [{i['pcf_id']}]")
    (pcf_dir / fn).write_text("\n".join(lines) + "\n")

lv = collections.Counter(i["level"] for i in pcf)
idx = ["# APQC Process Classification Framework (PCF) — Cross-Industry v7.4", "",
       "AI-ready conversion of `K014750_APQC Process Classification Framework (PCF) - Cross Industry - PDF Version 7.4.pdf` (August 2024).", "",
       "## What it is", "",
       "A taxonomy of cross-functional business processes used to compare organizational performance. It has 13 enterprise-level categories: 1.0–6.0 are operating processes, 7.0–13.0 are management and support services.", "",
       "## Levels and numbering", "",
       "| Level | Name | Code pattern | Count |", "|---|---|---|---|",
       f"| 1 | Category | `N.0` | {lv[1]} |", f"| 2 | Process Group | `N.N` | {lv[2]} |",
       f"| 3 | Process | `N.N.N` | {lv[3]} |", f"| 4 | Activity | `N.N.N.N` | {lv[4]} |",
       f"| 5 | Task | `N.N.N.N.N` | {lv[5]} |", "",
       "- `code` is the hierarchical number (e.g. `1.1.1`); its parent is the code with the last segment removed (level 2 parents are `N.0`).",
       "- `pcf_id` is APQC's stable 5-digit element ID. It identifies the concept, so it can appear twice when APQC reuses an element (13.7.5–13.7.11 and 13.8.5–13.8.11 share IDs).",
       "- Source gaps kept as-is: there is no 13.8.4 in the PDF, and 11.1.3.5 is printed twice (deduplicated here).", "",
       "## Files", "",
       "- `pcf.jsonl` — one JSON object per element: `code`, `pcf_id`, `name`, `level`, `level_name`, `parent_code`, `category`, `path`. Best for programmatic lookup and RAG.",
       "- One Markdown file per category (below), for reading or chunking by category.",
       "- `introduction.md` — full front matter of the PDF: overview, history, level definitions, numbering scheme, copyright.", "",
       "| Code | Category | PCF ID | Elements | File |", "|---|---|---|---|---|"]
for c in cats:
    n = c["code"].split(".")[0]
    cnt = sum(1 for i in pcf if i["code"].split(".")[0] == n)
    idx.append(f"| {c['code']} | {c['name']} | {c['pcf_id']} | {cnt} | [{c['file']}]({c['file']}) |")
idx += ["", "## Attribution", "",
        "APQC's Process Classification Framework® (PCF) is an open standard developed by APQC, a nonprofit that promotes benchmarking and best practices worldwide. The PCF is intended to facilitate organizational improvement through process management and benchmarking, regardless of industry, size, or geography. To download the full PCF or industry-specific versions of the PCF, as well as associated measures and benchmarking, please visit www.apqc.org/pcf."]
(pcf_dir / "README.md").write_text("\n".join(idx) + "\n")
(pcf_dir / "introduction.md").write_text(INTRO)

# ---------------- Business Process Catalog ----------------
import openpyxl
wb = openpyxl.load_workbook(sys.argv[3], read_only=True, data_only=True)
rows = list(wb.worksheets[0].iter_rows(values_only=True))
hdr = rows[1]
col = {h: k for k, h in enumerate(hdr)}
data = rows[2:]
bpc_dir = docs / "business-process-catalog-nov-2026"
shutil.rmtree(bpc_dir, ignore_errors=True)
bpc_dir.mkdir(parents=True)

FIELDS = [  # (output key, source column)
    ("microsoft_id", "Microsoft ID"), ("alternate_sequence_id", "Alternate process sequence ID"),
    ("catalog_status", "Catalog status"), ("process_type", "Process type"), ("article_status", "Article status"),
    ("author", "Author"), ("process_flow_status", "Business process flow status"),
    ("application_family", "Application family"), ("products", "Products"), ("module", "Module"),
    ("menu_path", "Menu path"), ("menu_item_name", "Menu item name"),
    ("apqc_id", "APQC ID"), ("apqc_description", "APQC description"),
    ("software_company", "Software development company"), ("software_solution", "Software solutions"),
    ("fit_gap_status", "Fit gap status"), ("update_comments", "Update comments"),
    ("microsoft_references", "Microsoft references"), ("partner_references", "Partner references"),
    ("area_path", "Area Path"), ("internal_references", "Internal references"), ("priority", "Priority"),
    ("process_flow_source", "Business process flow source"), ("scope", "Scope"),
    ("gap_solution_approach", "Gap solution approach"), ("automation_status", "Automation status"),
]
LEVEL = {"Tree": 0, "End to end": 1, "Process area": 2, "Process": 3, "Scenario": 4, "System process": 5, "Test case": 6}

def parent_of(seq):
    parts = seq.split(".")
    if len(parts) > 4:
        return ".".join(parts[:-1])
    for k in range(3, -1, -1):
        if int(parts[k]):
            parts[k] = "0" * len(parts[k])
            return ".".join(parts)
    return None

recs = {}
for r in data:
    seq = r[col["Process sequence ID"]]
    title = next(x for x in r[col["Title 1"]:col["Title 8"] + 1] if x)
    rec = {"sequence_id": seq, "type": r[col["Work item type"]], "level": LEVEL[r[col["Work item type"]]],
           "title": title.strip(), "parent_sequence_id": parent_of(seq)}
    for k, h in FIELDS:
        v = r[col[h]]
        if v in (None, ""):
            continue
        if k == "area_path":
            v = v.replace("Your Project Name Here\\", "").replace("\\", " > ")
        rec[k] = v.strip() if isinstance(v, str) else v
        if k == "apqc_id":
            rec[k] = str(rec[k]).rstrip(".")
    rec["description"] = clean(r[col["Description"]])
    recs[seq] = rec

missing = [s for s, x in recs.items() if x["parent_sequence_id"] and x["parent_sequence_id"] not in recs]
assert not missing, missing[:5]
kids = collections.defaultdict(list)
for s, x in recs.items():
    if x["parent_sequence_id"]:
        kids[x["parent_sequence_id"]].append(s)
for v in kids.values():
    v.sort()

def breadcrumb(s):
    out = []
    while s and recs[s]["level"] > 0:
        out.insert(0, recs[s]["title"])
        s = recs[s]["parent_sequence_id"]
    return out

with open(bpc_dir / "catalog.jsonl", "w") as f:
    for s in sorted(recs):
        x = dict(recs[s])
        bc = breadcrumb(s)
        x["end_to_end"] = bc[0] if bc else None
        x["path"] = " > ".join(bc)
        if not x["description"]:
            del x["description"]
        f.write(json.dumps(x, ensure_ascii=False) + "\n")

META = [("Type", "process_type"), ("Status", "catalog_status"), ("Module", "module"), ("Products", "products"),
        ("Menu path", "menu_path"), ("Menu item", "menu_item_name"), ("APQC", None),
        ("ISV solution", None), ("Alt. sequence", "alternate_sequence_id"), ("Functional area", "area_path"),
        ("References", "microsoft_references"), ("Partner references", "partner_references")]

def meta_lines(x):
    out = []
    for label, key in META:
        if label == "APQC":
            if x.get("apqc_id"):
                out.append(f"- APQC: {x['apqc_id']} {x.get('apqc_description', '')}".rstrip())
            continue
        if label == "ISV solution":
            if x.get("software_solution"):
                out.append(f"- ISV solution: {x['software_solution']} ({x.get('software_company', '')})")
            continue
        if x.get(key):
            out.append(f"- {label}: {x[key]}")
    return out

def norm(t):
    return re.sub(r"\W+", "", (t or "").lower())

e2e_index = []
for e2e in kids[min(recs)]:  # children of the root tree node
    E = recs[e2e]
    edir = bpc_dir / f"{e2e[:2]}-{slug(E['title'])}"
    edir.mkdir()
    pa_rows = []
    for pa in kids[e2e]:
        P = recs[pa]
        fn = f"{pa[:5].replace('.', '-')}-{slug(P['title'])}.md"
        L = [f"# {P['title']} ({pa})", "",
             f"End-to-end process: **{E['title']}** ({e2e}). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.",
             "Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).", ""]
        L += meta_lines(P) + ([""] if meta_lines(P) else [])
        if P["description"] and norm(P["description"]) != norm(E["description"]):
            L += [P["description"], ""]
        counts = collections.Counter()

        def emit(s, depth, parent_desc):
            x = recs[s]
            counts[x["type"]] += 1
            if x["type"] == "Test case":
                line = f"- `{s}` {x['title']}"
                if x["description"]:
                    line += " — " + x["description"].replace("\n", " ")
                L.append(line)
                return
            L.extend(["", f"{'#' * depth} {x['title']} ({s})", "", f"- Work item type: {x['type']}"])
            L.extend(meta_lines(x))
            if x["description"] and norm(x["description"]) != norm(parent_desc):
                L.extend(["", x["description"]])
            tcs = [k for k in kids[s] if recs[k]["type"] == "Test case"]
            if tcs:
                L.extend(["", "Test cases:", ""])
            for k in kids[s]:
                emit(k, depth + 1, x["description"])

        for k in kids[pa]:
            emit(k, 2, P["description"])
        (edir / fn).write_text("\n".join(L).rstrip() + "\n")
        pa_rows.append((pa, P["title"], counts, fn))
    # E2E README
    tot = sum((c for *_, c, _ in pa_rows), collections.Counter())
    R = [f"# {E['title']} ({e2e})", "", "End-to-end process from the Microsoft Dynamics 365 Business Process Catalog (Nov 2026).", ""]
    R += meta_lines(E) + [""]
    R += [E["description"], "", "## Process areas", "",
          "| Sequence | Process area | Processes | Scenarios | System processes | Test cases | File |", "|---|---|---|---|---|---|---|"]
    for pa, t, c, fn in pa_rows:
        R.append(f"| {pa} | {t} | {c['Process']} | {c['Scenario']} | {c['System process']} | {c['Test case']} | [{fn}]({fn}) |")
    (edir / "README.md").write_text("\n".join(R) + "\n")
    e2e_index.append((e2e, E["title"], len(pa_rows), tot, edir.name, E["description"]))

tc = collections.Counter(x["type"] for x in recs.values())
apqc_links = sum(1 for x in recs.values() if x.get("apqc_id"))
I = ["# Microsoft Dynamics 365 Business Process Catalog — Nov 2026", "",
     "AI-ready conversion of `Business Process Catalog NOV 2026.xlsx` (sheet `Sheet`, Azure DevOps work-item export).", "",
     "## Hierarchy", "",
     "The sequence ID encodes the tree. Four-part IDs `EE.AA.PPP.SSS` cover end-to-end (`EE`), process area (`AA`), process (`PPP`) and scenario (`SSS`); a zero segment means \"not at that level\". System processes and test cases append one more segment each.", "",
     "| Level | Work item type | Example sequence ID | Count |", "|---|---|---|---|"]
ex = {"End to end": "10.00.000.000", "Process area": "10.05.000.000", "Process": "10.05.010.000",
      "Scenario": "10.05.010.100", "System process": "10.05.010.100.020", "Test case": "10.05.010.100.020.100"}
for t, l in sorted(LEVEL.items(), key=lambda a: a[1])[1:]:
    I.append(f"| {l} | {t} | `{ex[t]}` | {tc[t]} |")
I += ["", "Parent rule: drop the last segment for 5–6 part IDs; for 4-part IDs zero the last non-zero segment (e.g. `10.05.010.100` → `10.05.010.000` → `10.05.000.000` → `10.00.000.000`).", "",
      "## Files", "",
      "- `catalog.jsonl` — one JSON object per work item (all 18,015 items). Keys: `sequence_id`, `parent_sequence_id`, `type`, `level`, `title`, `end_to_end`, `path` (title breadcrumb), `description`, plus whichever of these are filled: `microsoft_id`, `alternate_sequence_id`, `catalog_status`, `process_type`, `article_status`, `author`, `process_flow_status`, `application_family`, `products`, `module`, `menu_path`, `menu_item_name`, `apqc_id`, `apqc_description`, `software_company`, `software_solution`, `fit_gap_status`, `update_comments`, `microsoft_references`, `partner_references`, `internal_references`, `area_path`, `priority`, `process_flow_source`, `scope`, `gap_solution_approach`, `automation_status`.",
      "- One folder per end-to-end process, with a `README.md` overview and one Markdown file per process area. In Markdown, a description that repeats its parent's is omitted.", "",
      f"## Link to APQC PCF", "",
      f"{apqc_links} items carry an `apqc_id` that matches the `code` field in [`../apqc-pcf-cross-industry-v7.4/pcf.jsonl`](../apqc-pcf-cross-industry-v7.4/pcf.jsonl).", "",
      "## Dropped columns", "",
      "Every non-empty cell is kept in `catalog.jsonl`. Title 1–8 hold exactly one title per row, stored as `title` (the column it came from is `level`). Two columns with one value in every row are also left out: State (`New`) and Iteration Path (`Your Project Name Here`). The Area Path prefix `Your Project Name Here` is removed. Columns that are empty in every row are not listed: ID, Partner ID, Title 8, Assigned to, Industries, Scope approach, Baseline complexity, Business process owner, Workstream lead, Subject matter expert, Mavim ID, Mavim reference, Reason.", "",
      "## End-to-end processes", "",
      "| Seq | End-to-end process | Process areas | Processes | Scenarios | System processes | Test cases | Folder |", "|---|---|---|---|---|---|---|---|"]
for e, t, n, c, d, _ in e2e_index:
    I.append(f"| {e[:2]} | {t} | {n} | {c['Process']} | {c['Scenario']} | {c['System process']} | {c['Test case']} | [{d}/]({d}/README.md) |")
I += ["", "## Summaries", ""]
for e, t, n, c, d, desc in e2e_index:
    first = desc.split("\n\n")[0] if desc else ""
    I += [f"### {t}", "", first, ""]
(bpc_dir / "README.md").write_text("\n".join(I).rstrip() + "\n")
print("PCF", len(pcf), "BPC", len(recs), dict(tc), "apqc links", apqc_links)
