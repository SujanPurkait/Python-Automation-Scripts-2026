"""Convert images between formats (jpg/png/webp). Requires: pip install Pillow

Example:
    python convert_images.py ./photos --to webp --out-dir converted
"""
import argparse
from pathlib import Path
EXTS={".jpg",".jpeg",".png",".webp",".bmp",".gif"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder"); p.add_argument("--to", choices=["jpg","png","webp"], default="webp")
    p.add_argument("--quality", type=int, default=85); p.add_argument("--out-dir", default="converted")
    a=p.parse_args()
    try:
        from PIL import Image
    except ImportError:
        raise SystemExit("Install dependency first: pip install Pillow")
    src=Path(a.folder); out=Path(a.out_dir); out.mkdir(parents=True,exist_ok=True)
    count=0
    for f in sorted(src.iterdir()):
        if f.suffix.lower() not in EXTS: continue
        with Image.open(f) as img:
            if a.to=="jpg" and img.mode in ("RGBA","P"): img=img.convert("RGB")
            target=out/f"{f.stem}.{a.to}"
            img.save(target, quality=a.quality)
        print(f"{f.name} -> {target.name}"); count+=1
    print(f"Converted {count} image(s).")

if __name__=="__main__": main()
