"""Make the web copy of the CV (assets/cv.pdf) from the official PDF.

Usage: python tools/update_cv.py path/to/official_cv.pdf

The phone numbers are removed from the header. The script stops without
writing anything if it cannot do that safely. Needs PyMuPDF and the
Carlito font (Debian package fonts-crosextra-carlito).
"""
import hashlib
import re
import sys
from pathlib import Path

import pymupdf as fitz

FONT = Path("/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf")
OUT = Path(__file__).resolve().parent.parent / "assets" / "cv.pdf"
PHONE = re.compile(r"\+\s?\d[\d ()-]{6,}|\(\+\d+\)|\d(?:[ -]?\d){8,}")
EMAIL = re.compile(r"[\w.+-]+@bath\.ac\.uk")


def main(source):
    data = Path(source).read_bytes()
    mark = "source " + hashlib.sha256(data).hexdigest()
    if OUT.exists() and fitz.open(OUT).metadata.get("keywords") == mark:
        print("unchanged")
        return

    doc = fitz.open(stream=data, filetype="pdf")
    page = doc[0]
    lines = [
        line
        for block in page.get_text("dict")["blocks"]
        for line in block.get("lines", [])
        if PHONE.search("".join(s["text"] for s in line["spans"]))
    ]
    if len(lines) != 1:
        sys.exit(f"STOP: expected one line with phone numbers, found {len(lines)}")
    line = lines[0]
    text = "".join(s["text"] for s in line["spans"])
    email = EMAIL.search(text)
    if not email:
        sys.exit("STOP: no university email on the phone-number line")
    email = email.group()
    span = line["spans"][0]
    size, baseline = span["size"], span["origin"][1]
    colour = tuple(c / 255 for c in fitz.sRGB_to_rgb(span["color"]))
    name = span["font"].split("+")[-1]
    if "Carlito" not in span["font"]:
        sys.exit("STOP: the header font is no longer Carlito")
    if not FONT.exists():
        sys.exit(f"STOP: install the Carlito font ({FONT} is missing)")
    font = fitz.Font(fontfile=str(FONT))
    page.add_redact_annot(fitz.Rect(line["bbox"]) + (0, 1, 0, -1))
    page.apply_redactions()
    x = (page.rect.width - font.text_length(email, size)) / 2
    writer = fitz.TextWriter(page.rect, color=colour)
    writer.append((x, baseline), email, font=font, fontsize=size)
    writer.write_text(page)

    for p in doc:
        for link in p.get_links():
            if link.get("uri", "").startswith("tel:"):
                p.delete_link(link)
    doc.set_metadata({"title": "Manuel Villavieja Romero, CV", "keywords": mark})
    doc.del_xml_metadata()
    result = doc.tobytes(garbage=4, deflate=True)

    check = fitz.open(stream=result, filetype="pdf")
    left = "".join(p.get_text() for p in check)
    left += "".join(l.get("uri", "") for p in check for l in p.get_links())
    if PHONE.search(left) or email not in left:
        sys.exit("STOP: the check on the finished file failed")
    OUT.write_bytes(result)
    print("updated")


if __name__ == "__main__":
    main(sys.argv[1])
