"""Remove duplicate lines from a text file, keeping first occurrence order.

Example:
    python remove_duplicate_lines.py list.txt -o clean.txt
"""
import argparse
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input"); p.add_argument("-o","--output")
    p.add_argument("--ignore-case", action="store_true")
    p.add_argument("--sort", action="store_true", help="Sort the result A-Z")
    a=p.parse_args()
    lines=Path(a.input).read_text(encoding="utf-8").splitlines()
    seen=set(); kept=[]
    for line in lines:
        key=line.lower() if a.ignore_case else line
        if key not in seen:
            seen.add(key); kept.append(line)
    if a.sort: kept.sort(key=str.lower)
    output=a.output or str(Path(a.input).with_suffix(".clean.txt"))
    Path(output).write_text("\n".join(kept)+"\n",encoding="utf-8")
    print(f"{len(lines)} line(s) -> {len(kept)} unique line(s), saved {output}")

if __name__=="__main__": main()
