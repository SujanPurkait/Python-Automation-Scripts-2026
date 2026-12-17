"""Generate a QR code PNG for text or a URL. Requires: pip install qrcode[pil]

Example:
    python qr_code_generator.py "https://example.com" -o qr.png
"""
import argparse

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("text", help="Text or URL to encode")
    p.add_argument("-o","--output", default="qr-code.png")
    p.add_argument("--size", type=int, default=10, help="Box size in pixels")
    a=p.parse_args()
    try:
        import qrcode
    except ImportError:
        raise SystemExit("Install dependency first: pip install qrcode[pil]")
    img=qrcode.make(a.text, box_size=a.size, border=2)
    img.save(a.output)
    print(f"Saved QR code -> {a.output}")

if __name__=="__main__": main()
