"""Validate the format of email addresses in a text/CSV file.
Format check only: it does not send mail or contact any server.

Example:
    python validate_email_list.py emails.txt -o valid.txt
"""
import argparse, re
from pathlib import Path
PATTERN=re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input"); p.add_argument("-o","--output", help="Write valid addresses here")
    a=p.parse_args()
    lines=[l.strip().strip(",;") for l in Path(a.input).read_text(encoding="utf-8").splitlines()]
    candidates=[l for l in lines if l]
    valid=[e for e in candidates if PATTERN.match(e)]
    invalid=[e for e in candidates if not PATTERN.match(e)]
    print(f"Total: {len(candidates)} | Valid format: {len(valid)} | Invalid: {len(invalid)}")
    for e in invalid: print(f"  invalid: {e}")
    if a.output:
        Path(a.output).write_text("\n".join(valid)+"\n",encoding="utf-8")
        print(f"Valid addresses saved -> {a.output}")

if __name__=="__main__": main()
