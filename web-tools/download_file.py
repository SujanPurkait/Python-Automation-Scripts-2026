"""Download a file from a URL with a simple progress display.
Only download files you have the right to download.

Example:
    python download_file.py https://example.com/file.zip -o file.zip
"""
import argparse, urllib.request
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("url"); p.add_argument("-o","--output")
    a=p.parse_args()
    output=Path(a.output or a.url.rstrip("/").split("/")[-1] or "download.bin")
    req=urllib.request.Request(a.url, headers={"User-Agent":"download-file/1.0"})
    with urllib.request.urlopen(req) as r, open(output,"wb") as f:
        total=int(r.headers.get("Content-Length") or 0); done=0
        while True:
            chunk=r.read(1024*64)
            if not chunk: break
            f.write(chunk); done+=len(chunk)
            if total: print(f"\r{done/total*100:.1f}% ({done//1024} KB)", end="")
    print(f"\nSaved {output} ({output.stat().st_size//1024} KB)")

if __name__=="__main__": main()
