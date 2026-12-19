"""Build data/isic-rev4.csv and data/isic-rev5.csv from the UN Statistics Division files in archive/.
    pip install openpyxl && python3 scripts/build.py

  ISIC_Rev_4_english_structure.txt   Rev.4 codes and titles (CSV text, Latin-1)
  ISIC_Rev_5_english_structure.xlsx  Rev.5 codes and titles
  ISIC5_Exp_Notes_11Mar2024.xlsx     Rev.5 explanatory notes; its plain code column drops leading zeros,
                                     so notes are joined on the section-prefixed code (e.g. A0111 -> 0111)

Each row gets its level (section, division, group, class), its section letter and its parent code.
The build stops if a code is repeated, has an unexpected shape, or has no parent; or if a Rev.5 code has no notes row.
"""
import csv, pathlib, re
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"
LEVELS = {1: "section", 2: "division", 3: "group", 4: "class"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


def clean(text):
    if text is None:
        return ""
    text = str(text).replace("_x000D_", "\n").replace("\r", "\n")
    return re.sub(r"\n{2,}", "\n", text).strip()


def hierarchy(pairs):
    rows, seen, section = [], set(), ""
    for code, title in pairs:
        code = code.strip()
        if code in seen:
            fail(f"repeated code {code}")
        seen.add(code)
        if re.fullmatch(r"[A-Z]", code):
            level, section, parent = 1, code, ""
        elif re.fullmatch(r"\d{2,4}", code):
            level = len(code)
            parent = section if level == 2 else code[:-1]
        else:
            fail(f"unexpected code {code!r}")
        if parent and parent not in seen:
            fail(f"{code}: parent {parent} not listed before it")
        rows.append({"code": code, "title": title.strip(), "level": LEVELS[level], "section": section, "parent": parent})
    return rows


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


with open(A / "ISIC_Rev_4_english_structure.txt", encoding="latin-1", newline="") as f:
    rev4 = hierarchy((r["Code"], r["Description"]) for r in csv.DictReader(f))

ws = openpyxl.load_workbook(A / "ISIC_Rev_5_english_structure.xlsx", read_only=True).worksheets[0]
rev5 = hierarchy((str(r[0]), str(r[1])) for r in list(ws.iter_rows(values_only=True))[1:] if r[0] is not None)

ws = openpyxl.load_workbook(A / "ISIC5_Exp_Notes_11Mar2024.xlsx", read_only=True).worksheets[0]
notes = {}
for r in list(ws.iter_rows(values_only=True))[1:]:
    if r[0] is None:
        continue
    key = str(r[0]).strip()
    key = key if len(key) == 1 else key[1:]
    notes[key] = {"introductory_text": clean(r[3]), "includes": clean(r[4]), "includes_also": clean(r[5]), "excludes": clean(r[6])}
for row in rev5:
    if row["code"] not in notes:
        fail(f"Rev.5 {row['code']} has no explanatory notes row")
    row.update(notes[row["code"]])
if len(notes) != len(rev5):
    fail(f"{len(notes)} notes rows for {len(rev5)} codes")

write("isic-rev4.csv", rev4)
write("isic-rev5.csv", rev5)
