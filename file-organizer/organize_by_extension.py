"""Organize files in a folder into sub-folders by extension.

Example:
    python organize_by_extension.py ~/Downloads --dry-run
    python organize_by_extension.py ~/Downloads
"""
import argparse, shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg",".jpeg",".png",".gif",".webp",".svg"},
    "Documents": {".pdf",".doc",".docx",".txt",".md",".odt"},
    "Spreadsheets": {".xls",".xlsx",".csv"},
    "Audio": {".mp3",".wav",".flac",".ogg"},
    "Video": {".mp4",".mkv",".mov",".avi"},
    "Archives": {".zip",".tar",".gz",".rar",".7z"},
    "Code": {".py",".js",".html",".css",".java",".c",".cpp"},
}

def category_for(suffix):
    suffix=suffix.lower()
    for name, exts in CATEGORIES.items():
        if suffix in exts: return name
    return "Others"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", help="Folder to organize")
    p.add_argument("--dry-run", action="store_true", help="Show planned moves only")
    a=p.parse_args()
    folder=Path(a.folder).expanduser()
    if not folder.is_dir(): raise SystemExit(f"Not a folder: {folder}")
    moved=0
    for item in sorted(folder.iterdir()):
        if not item.is_file(): continue
        dest_dir=folder/category_for(item.suffix)
        dest=dest_dir/item.name
        n=1
        while dest.exists():
            dest=dest_dir/f"{item.stem} ({n}){item.suffix}"; n+=1
        print(f"{item.name} -> {dest_dir.name}/{dest.name}")
        if not a.dry_run:
            dest_dir.mkdir(exist_ok=True); shutil.move(str(item), str(dest))
        moved+=1
    print(f"{'Would move' if a.dry_run else 'Moved'} {moved} file(s).")

if __name__=="__main__": main()
