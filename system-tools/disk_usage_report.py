"""Report the largest files and folders under a directory.

Example:
    python disk_usage_report.py ~/Downloads --top 20
"""
import argparse
from pathlib import Path

def human(n):
    for unit in ("B","KB","MB","GB","TB"):
        if n<1024: return f"{n:.1f} {unit}"
        n/=1024
    return f"{n:.1f} PB"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", nargs="?", default=".")
    p.add_argument("--top", type=int, default=15)
    a=p.parse_args()
    root=Path(a.folder).expanduser()
    if not root.is_dir(): raise SystemExit(f"Not a folder: {root}")
    files=[]
    for f in root.rglob("*"):
        try:
            if f.is_file(): files.append((f.stat().st_size,f))
        except OSError: pass
    files.sort(reverse=True)
    total=sum(s for s,_ in files)
    print(f"Total: {human(total)} in {len(files)} file(s)\n")
    print(f"Largest {min(a.top,len(files))} files:")
    for size,f in files[:a.top]:
        print(f"  {human(size):>10}  {f}")

if __name__=="__main__": main()
