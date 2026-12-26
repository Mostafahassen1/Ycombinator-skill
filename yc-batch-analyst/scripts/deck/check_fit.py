"""Check that no text box in a .pptx overflows, using real Windows font metrics.

Usage: python check_fit.py deck.pptx
Needs python-pptx and Pillow. Works without PowerPoint or LibreOffice.
Exit code 1 if any box overflows.
"""
import os
import sys

from PIL import ImageFont
from pptx import Presentation
from pptx.util import Emu

FONT_DIR = os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts")
FILES = {"Calibri": ("calibri.ttf", "calibrib.ttf"), "Cambria": ("cambria.ttc", "cambriab.ttf"),
         "Arial": ("arial.ttf", "arialbd.ttf")}
BU = "{http://schemas.openxmlformats.org/drawingml/2006/main}buChar"


def font(face, bold, pt):
    f = FILES.get(face, FILES["Calibri"])[1 if bold else 0]
    return ImageFont.truetype(os.path.join(FONT_DIR, f), int(pt * 100))


def needed_height(tf, width_pt):
    total = 0
    for p in tf.paragraphs:
        runs = [r for r in p.runs if r.text]
        if not runs:
            continue
        pt = max((r.font.size.pt if r.font.size else 18) for r in runs)
        bullet = p._p.pPr is not None and p._p.pPr.find(BU) is not None
        f = font(runs[0].font.name or "Calibri", any(r.font.bold for r in runs), pt)
        avail = width_pt - (18 if bullet else 0)
        lines, cur = 1, ""
        for w in "".join(r.text for r in runs).split(" "):
            t = (cur + " " + w).strip()
            if f.getlength(t) / 100 > avail and cur:
                lines, cur = lines + 1, w
            else:
                cur = t
        total += lines * pt * 1.2 + (4 if bullet else 0)
    return total


def main():
    prs = Presentation(sys.argv[1])
    bad = 0
    for i, slide in enumerate(prs.slides, 1):
        for sh in slide.shapes:
            if not sh.has_text_frame or not sh.text_frame.text.strip():
                continue
            w, h = Emu(sh.width).inches * 72, Emu(sh.height).inches * 72
            need = needed_height(sh.text_frame, w)
            if need > h * 1.02:
                bad += 1
                print(f"slide {i}: needs {need:.0f}pt, box is {h:.0f}pt: {sh.text_frame.text[:60]!r}")
    print(f"{len(prs.slides)} slides, {bad} overflowing text boxes")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
