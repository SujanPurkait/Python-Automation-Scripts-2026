"""Find duplicate files by SHA-256 hash (report only, deletes nothing).

Example:
    python find_duplicate_files.py ~/Documents
"""
import argparse, hashlib
from collections import defaultdict
from pathlib import Path

def sha256(path, chunk=1024*1024):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        while True:
            data=f.read(chunk)
            if not data: break
            h.update(data)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder"); p.add_argument("--min-size", type=int, default=1, help="Minimum bytes")
    a=p.parse_args()
    root=Path(a.folder).expanduser()
    if not root.is_dir(): raise SystemExit(f"Not a folder: {root}")
    by_hash=defaultdict(list)
    for f in root.rglob("*"):
        if f.is_file() and f.stat().st_size>=a.min_size:
            try: by_hash[sha256(f)].append(f)
            except OSError as e: print(f"Skipped {f}: {e}")
    groups=[v for v in by_hash.values() if len(v)>1]
    wasted=0
    for group in groups:
        size=group[0].stat().st_size; wasted+=size*(len(group)-1)
        print(f"\n{len(group)} copies, {size} bytes each:")
        for f in group: print(f"  {f}")
    print(f"\nDuplicate groups: {len(groups)} | Reclaimable space: {wasted/1024/1024:.2f} MB")

if __name__=="__main__": main()
