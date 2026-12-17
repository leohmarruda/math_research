"""Check that guideline references are consistent. Run from anywhere:

    python GUIDELINES/check_guidelines.py

Reports (1) guideline file names mentioned in guideline files, the root CLAUDE.md,
SHARED READMEs and project CLAUDE.md / AGENTS.md / README.md that do not exist,
(2) operating prompts over 8,000 characters, (3) version numbers in a file's own
header that disagree with its file name. Exit code 1 if anything is reported.
Reports, archives and tmp folders are historical and are not checked.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "GUIDELINES"
NAME = re.compile(r"\b((?:math|psychology|philosophy|algorithmic|literature|model|review|editing)_[a-z_]*_v\d+_\d+\.(?:md|txt|csv))\b")
SKIP = {"ARCHIVE", "reports", "tmp", "archive", "archived", "archive_unedited", ".git", "node_modules"}

existing = {p.name for p in GUIDE.rglob("*") if p.is_file() and ".git" not in p.parts}
problems = []

def checked_files():
    for p in GUIDE.rglob("*.md"):
        if ".git" not in p.parts:
            yield p
    for name in ("CLAUDE.md",):
        yield ROOT / name
    for sub in (ROOT / "SHARED").rglob("README.md"):
        if not SKIP & set(sub.parts):
            yield sub
    for proj in ROOT.iterdir():
        if proj.is_dir() and proj.name.split("_")[0] in {"comp", "math", "phil", "review"}:
            for name in ("CLAUDE.md", "AGENTS.md", "README.md"):
                f = proj / name
                if f.exists():
                    yield f

for f in checked_files():
    text = f.read_text(encoding="utf-8", errors="replace")
    for ref in sorted(set(NAME.findall(text))):
        if ref not in existing:
            problems.append(f"{f.relative_to(ROOT)}: names missing file {ref}")

for p in GUIDE.rglob("*prompt*_v*.md"):
    n = len(p.read_text(encoding="utf-8"))
    if n >= 8000:
        problems.append(f"{p.relative_to(ROOT)}: {n} characters (limit 8,000)")

for p in GUIDE.rglob("*_v*_*.md"):
    m = re.search(r"_v(\d+)_(\d+)\.md$", p.name)
    head = p.read_text(encoding="utf-8").split("\n", 8)[:8]
    for line in head:
        v = re.search(r"[Vv]ersion (\d+)\.(\d+)\b|^\*?v(\d+)\.(\d+),", line)
        if v:
            got = tuple(int(x) for x in v.groups() if x)
            want = (int(m.group(1)), int(m.group(2)))
            if got != want and "Companion" not in line and "Adapted" not in line:
                problems.append(f"{p.relative_to(ROOT)}: header says {got[0]}.{got[1]}, file name says {want[0]}.{want[1]}")
            break

print("\n".join(problems) if problems else "OK: no reference or version problems found")
sys.exit(1 if problems else 0)
