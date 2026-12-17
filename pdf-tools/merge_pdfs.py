"""Merge several PDF files into one. Requires: pip install pypdf

Example:
    python merge_pdfs.py a.pdf b.pdf -o merged.pdf
"""
import argparse
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", nargs="+", help="PDF files, in order")
    p.add_argument("-o","--output", default="merged.pdf")
    a=p.parse_args()
    try:
        from pypdf import PdfWriter
    except ImportError:
        raise SystemExit("Install dependency first: pip install pypdf")
    writer=PdfWriter()
    for name in a.inputs:
        path=Path(name)
        if not path.is_file(): raise SystemExit(f"File not found: {path}")
        writer.append(str(path)); print(f"Added {path}")
    with open(a.output,"wb") as f: writer.write(f)
    print(f"Saved {a.output}")

if __name__=="__main__": main()
