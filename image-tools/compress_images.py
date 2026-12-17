"""Compress JPG/PNG images and report space saved. Requires: pip install Pillow

Example:
    python compress_images.py ./photos --quality 75 --out-dir compressed
"""
import argparse
from pathlib import Path
EXTS={".jpg",".jpeg",".png"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder"); p.add_argument("--quality", type=int, default=75)
    p.add_argument("--out-dir", default="compressed")
    a=p.parse_args()
    try:
        from PIL import Image
    except ImportError:
        raise SystemExit("Install dependency first: pip install Pillow")
    src=Path(a.folder); out=Path(a.out_dir); out.mkdir(parents=True,exist_ok=True)
    before=after=count=0
    for f in sorted(src.iterdir()):
        if f.suffix.lower() not in EXTS: continue
        before+=f.stat().st_size
        with Image.open(f) as img:
            if f.suffix.lower() in (".jpg",".jpeg"):
                img.convert("RGB").save(out/f.name, quality=a.quality, optimize=True)
            else:
                img.save(out/f.name, optimize=True)
        after+=(out/f.name).stat().st_size; count+=1
        print(f"{f.name}: {f.stat().st_size//1024} KB -> {(out/f.name).stat().st_size//1024} KB")
    if before: print(f"{count} image(s), saved {(before-after)/before*100:.1f}%")

if __name__=="__main__": main()
