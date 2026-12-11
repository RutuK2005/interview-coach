"""Join every context file into ALL_IN_ONE.md, for AI apps that take a single upload.

Run from the repo folder:  python build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent
parts = [ROOT / "INTERVIEWER.md", ROOT / "CONTEXT.md", ROOT / "PROGRESS.md"]
parts += sorted((ROOT / "projects").glob("*.md"))

out = ["# Interview coach: all files in one\n",
       "Sections, in order: interviewer instructions, context about me, progress log, then one section per project.\n"]
for p in parts:
    out.append(f"\n\n---\n\n<!-- file: {p.relative_to(ROOT).as_posix()} -->\n\n")
    out.append(p.read_text(encoding="utf-8").strip() + "\n")

(ROOT / "ALL_IN_ONE.md").write_text("".join(out), encoding="utf-8")
print(f"ALL_IN_ONE.md: {sum(len(x) for x in out):,} characters from {len(parts)} files")
