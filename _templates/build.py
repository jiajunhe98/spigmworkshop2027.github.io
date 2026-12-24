"""Rebuild site downloads with Python 3, pdfLaTeX and BibTeX."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT.parent / "assets" / "templates"
TRACKS = {
    "main": ("Standard Research Track", "4-9", "Disclose AI use under the ICLR 2027 author policy."),
    "tiny": ("Tiny Paper Track", "3-5", "Papers must be primarily human-authored. Disclose any AI assistance.\nAI-generated papers are not permitted."),
    "ai": ("AI Research Track", "4-9", "Keep the AI header and footer on every page. Document all human intervention."),
}
SOURCE = "https://github.com/ICLR/Master-Template/tree/46ed6f4c6cef5b175dde23639e77d44c3463b230/iclr2027"


def build(track, title, pages, policy):
    out = OUTPUT / ("spigm2027-" + track)
    with tempfile.TemporaryDirectory() as temp:
        wd = Path(temp)
        for src in (ROOT / "common").iterdir():
            if src.suffix in {".sty", ".bst", ".tex", ".bib"}:
                shutil.copyfile(src, wd / src.name)
        shutil.copyfile(ROOT / (track + ".tex"), wd / "main.tex")
        (wd / "README.txt").write_text(f"""SPIGM at ICLR 2027 | {title}

Use {pages} pages of main text. The preview is a short formatting guide.
{policy}

Upload this ZIP to Overleaf as a new project, or unpack it locally.
Use main.tex as your root document and pdfLaTeX as your compiler.
Run latexmk -pdf main.tex or use pdflatex, bibtex, pdflatex, pdflatex on main.
The project uses standard TeX Live packages including fancyhdr and natbib.

Replace all guidance, example citations and sample records. Keep the track
option, AI use statement and workshop page marks. The default is anonymous.
Enable the commented final-copy command only for the accepted version.

The unmodified ICLR 2027 style, BibTeX style and optional math commands come from
{SOURCE}
SPIGM-specific formatting is in spigm2027.sty.
""", encoding="utf-8")
        sources = sorted(wd.iterdir())
        latex = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
        for command in [latex, ["bibtex", "main"], latex, latex]:
            proc = subprocess.run(command, cwd=wd, env={**os.environ, "SOURCE_DATE_EPOCH": "1798070400"},
                                  capture_output=True, text=True, errors="replace")
            if proc.returncode:
                raise RuntimeError(proc.stdout[-2000:] + proc.stderr[-1000:])
        print(track, proc.stdout.split("Output written on ")[-1].splitlines()[0])
        for line in proc.stdout.splitlines():
            if any(msg in line for msg in ("Warning", "Overfull", "Underfull", "undefined")):
                print(line)
        shutil.copyfile(wd / "main.pdf", out.with_suffix(".pdf"))
        with ZipFile(out.with_suffix(".zip"), "w") as archive:
            for src in sources:
                archive.writestr(ZipInfo(src.name, (2026, 12, 24, 0, 0, 0)), src.read_bytes(), ZIP_DEFLATED)


if __name__ == "__main__":
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for key, details in TRACKS.items():
        build(key, *details)
