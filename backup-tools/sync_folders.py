"""Copy new/changed files from a source folder to a destination folder.
Never deletes anything in the destination.

Example:
    python sync_folders.py ./project ./project-copy --dry-run
"""
import argparse, shutil
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source"); p.add_argument("destination")
    p.add_argument("--dry-run", action="store_true")
    a=p.parse_args()
    src=Path(a.source).expanduser(); dst=Path(a.destination).expanduser()
    if not src.is_dir(): raise SystemExit(f"Not a folder: {src}")
    copied=skipped=0
    for f in src.rglob("*"):
        if not f.is_file(): continue
        target=dst/f.relative_to(src)
        if target.exists() and target.stat().st_size==f.stat().st_size \
           and target.stat().st_mtime>=f.stat().st_mtime:
            skipped+=1; continue
        print(f"{'Would copy' if a.dry_run else 'Copy'}: {f.relative_to(src)}")
        if not a.dry_run:
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(f,target)
        copied+=1
    print(f"{'Would copy' if a.dry_run else 'Copied'} {copied}, skipped {skipped} unchanged.")

if __name__=="__main__": main()
