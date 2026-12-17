"""List or remove empty folders (dry-run by default behaviour via flag).

Example:
    python clean_empty_folders.py ./project --dry-run
    python clean_empty_folders.py ./project --delete
"""
import argparse
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder"); p.add_argument("--delete", action="store_true", help="Actually remove them")
    p.add_argument("--dry-run", action="store_true", help="Only list (default)")
    a=p.parse_args()
    root=Path(a.folder).expanduser()
    if not root.is_dir(): raise SystemExit(f"Not a folder: {root}")
    empties=[d for d in sorted(root.rglob("*"), reverse=True) if d.is_dir() and not any(d.iterdir())]
    for d in empties: print(d)
    if a.delete and not a.dry_run:
        removed=0
        for d in empties:
            try: d.rmdir(); removed+=1
            except OSError: pass
        print(f"Removed {removed} empty folder(s).")
    else:
        print(f"Found {len(empties)} empty folder(s). Use --delete to remove.")

if __name__=="__main__": main()
