"""Resize images to a maximum width, keeping aspect ratio.
Requires: pip install Pillow

Example:
    python resize_images.py ./photos --width 1200 --out-dir resized
"""
import argparse
from pathlib import Path
EXTS={".jpg",".jpeg",".png",".webp",".bmp"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder"); p.add_argument("--width", type=int, default=1200)
    p.add_argument("--out-dir", default="resized")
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
            if img.width>a.width:
                h=round(img.height*a.width/img.width)
                img=img.resize((a.width,h), Image.LANCZOS)
            img.save(out/f.name)
        print(f"{f.name} -> {out/f.name}"); count+=1
    print(f"Processed {count} image(s).")

if __name__=="__main__": main()
