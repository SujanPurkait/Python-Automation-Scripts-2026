"""Rename files in a folder sequentially, e.g. photo_001.jpg.

Example:
    python rename_files_sequentially.py ./photos --prefix photo --dry-run
"""
import argparse
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder"); p.add_argument("--prefix", default="file")
    p.add_argument("--start", type=int, default=1)
    p.add_argument("--ext", help="Only rename this extension, e.g. .jpg")
    p.add_argument("--dry-run", action="store_true")
    a=p.parse_args()
    folder=Path(a.folder).expanduser()
    if not folder.is_dir(): raise SystemExit(f"Not a folder: {folder}")
    files=[f for f in sorted(folder.iterdir()) if f.is_file() and (not a.ext or f.suffix.lower()==a.ext.lower())]
    # Two-phase rename avoids collisions with existing target names.
    plan=[]
    for i,f in enumerate(files, start=a.start):
        plan.append((f, folder/f"{a.prefix}_{i:03d}{f.suffix.lower()}"))
    for old,new in plan: print(f"{old.name} -> {new.name}")
    if a.dry_run:
        print(f"Would rename {len(plan)} file(s)."); return
    temps=[]
    for i,(old,new) in enumerate(plan):
        tmp=folder/f".__rename_tmp_{i}__{old.suffix}"
        old.rename(tmp); temps.append((tmp,new))
    for tmp,new in temps: tmp.rename(new)
    print(f"Renamed {len(plan)} file(s).")

if __name__=="__main__": main()
