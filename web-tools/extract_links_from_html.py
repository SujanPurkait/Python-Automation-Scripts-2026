"""List all links in a local HTML file (no web scraping).

Example:
    python extract_links_from_html.py page.html --unique
"""
import argparse
from html.parser import HTMLParser
from pathlib import Path

class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]
    def handle_starttag(self, tag, attrs):
        if tag=="a":
            href=dict(attrs).get("href")
            if href: self.links.append(href)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("html_file"); p.add_argument("--unique", action="store_true")
    p.add_argument("-o","--output")
    a=p.parse_args()
    parser=LinkParser()
    parser.feed(Path(a.html_file).read_text(encoding="utf-8", errors="ignore"))
    links=sorted(set(parser.links)) if a.unique else parser.links
    text="\n".join(links)+"\n"
    if a.output:
        Path(a.output).write_text(text,encoding="utf-8"); print(f"Saved {len(links)} link(s) -> {a.output}")
    else:
        print(text, end=""); print(f"-- {len(links)} link(s)")

if __name__=="__main__": main()
