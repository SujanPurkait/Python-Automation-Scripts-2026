"""Extract text from a PDF into a .txt file. Requires: pip install pypdf

Example:
    python extract_pdf_text.py report.pdf -o report.txt
"""
import argparse

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input"); p.add_argument("-o","--output")
    a=p.parse_args()
    try:
        from pypdf import PdfReader
    except ImportError:
        raise SystemExit("Install dependency first: pip install pypdf")
    reader=PdfReader(a.input)
    parts=[]
    for i,page in enumerate(reader.pages,1):
        parts.append(f"\n--- Page {i} ---\n"+(page.extract_text() or ""))
    text="\n".join(parts).strip()+"\n"
    output=a.output or (a.input.rsplit(".",1)[0]+".txt")
    with open(output,"w",encoding="utf-8") as f: f.write(text)
    print(f"Extracted {len(reader.pages)} page(s) -> {output} ({len(text)} characters)")

if __name__=="__main__": main()
