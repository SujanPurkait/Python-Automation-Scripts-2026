"""Check whether websites you own/manage respond, and how fast.

Example:
    python website_status_checker.py https://example.com https://python.org
    python website_status_checker.py --file urls.txt
"""
import argparse, time, urllib.request, urllib.error

def check(url, timeout):
    if not url.startswith(("http://","https://")): url="https://"+url
    req=urllib.request.Request(url, headers={"User-Agent":"status-checker/1.0"}, method="GET")
    start=time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, round((time.time()-start)*1000)
    except urllib.error.HTTPError as e:
        return e.code, round((time.time()-start)*1000)
    except Exception as e:
        return f"ERROR: {e}", round((time.time()-start)*1000)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("urls", nargs="*"); p.add_argument("--file", help="Text file, one URL per line")
    p.add_argument("--timeout", type=float, default=10)
    a=p.parse_args()
    urls=list(a.urls)
    if a.file:
        urls += [l.strip() for l in open(a.file,encoding="utf-8") if l.strip() and not l.startswith("#")]
    if not urls: raise SystemExit("Give at least one URL or --file.")
    for url in urls:
        status, ms = check(url, a.timeout)
        print(f"{status}\t{ms} ms\t{url}")

if __name__=="__main__": main()
