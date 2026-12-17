"""Split a PDF into one file per page, or extract a page range.
Requires: pip install pypdf

Examples:
    python split_pdf.py report.pdf --out-dir pages
    python split_pdf.py report.pdf --pages 2-5 -o excerpt.pdf
"""
import argparse
from pathlib import Path

def parse_range(text, total):
    if "-" in text:
        s,e=text.split("-",1); start,end=int(s),int(e)
    else:
        start=end=int(text)
    if not (1<=start<=end<=total): raise SystemExit(f"Pages must be within 1-{total}")
    return start,end

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input"); p.add_argument("--pages", help="Range like 2-5")
    p.add_argument("-o","--output", default="excerpt.pdf")
    p.add_argument("--out-dir", default="split-pages")
    a=p.parse_args()
    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError:
        raise SystemExit("Install dependency first: pip install pypdf")
    reader=PdfReader(a.input); total=len(reader.pages)
    if a.pages:
        start,end=parse_range(a.pages,total); writer=PdfWriter()
        for i in range(start-1,end): writer.add_page(reader.pages[i])
        with open(a.output,"wb") as f: writer.write(f)
        print(f"Saved pages {start}-{end} to {a.output}")
    else:
        out=Path(a.out_dir); out.mkdir(parents=True,exist_ok=True)
        stem=Path(a.input).stem
        for i,page in enumerate(reader.pages,1):
            writer=PdfWriter(); writer.add_page(page)
            with open(out/f"{stem}-page-{i:03d}.pdf","wb") as f: writer.write(f)
        print(f"Saved {total} page file(s) to {out}/")

if __name__=="__main__": main()
