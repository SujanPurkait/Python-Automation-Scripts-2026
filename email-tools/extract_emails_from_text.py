"""Extract email addresses from your own text files (deduplicated).

Example:
    python extract_emails_from_text.py notes.txt -o emails.txt
"""
import argparse, re
from pathlib import Path
PATTERN=re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", nargs="+"); p.add_argument("-o","--output")
    a=p.parse_args()
    found=set()
    for name in a.inputs:
        text=Path(name).read_text(encoding="utf-8", errors="ignore")
        found.update(e.lower() for e in PATTERN.findall(text))
    emails=sorted(found)
    if a.output:
        Path(a.output).write_text("\n".join(emails)+"\n",encoding="utf-8")
        print(f"Saved {len(emails)} unique email(s) -> {a.output}")
    else:
        print("\n".join(emails)); print(f"-- {len(emails)} unique email(s)")

if __name__=="__main__": main()
