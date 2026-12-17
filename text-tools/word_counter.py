"""Count words, characters, lines and top words in a text file.

Example:
    python word_counter.py article.txt --top 15
"""
import argparse, re
from collections import Counter
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file"); p.add_argument("--top", type=int, default=10)
    a=p.parse_args()
    text=Path(a.file).read_text(encoding="utf-8", errors="ignore")
    words=re.findall(r"[A-Za-z']+", text.lower())
    print(f"Characters: {len(text)}")
    print(f"Words: {len(words)}")
    print(f"Lines: {text.count(chr(10))+1 if text else 0}")
    print(f"Unique words: {len(set(words))}")
    print(f"Reading time: ~{max(1, round(len(words)/200))} minute(s)")
    print(f"\nTop {a.top} words:")
    for word,count in Counter(words).most_common(a.top):
        print(f"  {word}: {count}")

if __name__=="__main__": main()
