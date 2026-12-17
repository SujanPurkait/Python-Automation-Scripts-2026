"""Find and replace text across files in a folder (dry-run supported).

Example:
    python find_replace_in_files.py ./docs "old name" "new name" --ext .md --dry-run
"""
import argparse
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder"); p.add_argument("old"); p.add_argument("new")
    p.add_argument("--ext", default=".txt", help="File extension to process")
    p.add_argument("--dry-run", action="store_true")
    a=p.parse_args()
    root=Path(a.folder)
    if not root.is_dir(): raise SystemExit(f"Not a folder: {root}")
    changed=total=0
    for f in root.rglob(f"*{a.ext}"):
        try: text=f.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError): continue
        n=text.count(a.old)
        if n:
            total+=n; changed+=1
            print(f"{f}: {n} replacement(s)")
            if not a.dry_run:
                f.write_text(text.replace(a.old,a.new),encoding="utf-8")
    print(f"{'Would change' if a.dry_run else 'Changed'} {total} occurrence(s) in {changed} file(s).")

if __name__=="__main__": main()
