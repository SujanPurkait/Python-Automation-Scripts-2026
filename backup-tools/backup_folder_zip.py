"""Back up a folder into a timestamped ZIP archive.

Example:
    python backup_folder_zip.py ~/Documents --out-dir ~/Backups
"""
import argparse, zipfile
from datetime import datetime
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder"); p.add_argument("--out-dir", default=".")
    a=p.parse_args()
    src=Path(a.folder).expanduser()
    if not src.is_dir(): raise SystemExit(f"Not a folder: {src}")
    out_dir=Path(a.out_dir).expanduser(); out_dir.mkdir(parents=True,exist_ok=True)
    stamp=datetime.now().strftime("%Y%m%d-%H%M%S")
    archive=out_dir/f"{src.name}-backup-{stamp}.zip"
    count=0
    with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED) as z:
        for f in src.rglob("*"):
            if f.is_file():
                z.write(f, f.relative_to(src.parent)); count+=1
    print(f"Backed up {count} file(s) -> {archive} ({archive.stat().st_size//1024} KB)")

if __name__=="__main__": main()
