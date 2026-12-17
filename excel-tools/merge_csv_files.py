"""Merge CSV files that share the same header into one file.

Example:
    python merge_csv_files.py jan.csv feb.csv -o all.csv
    python merge_csv_files.py ./exports --pattern "*.csv" -o all.csv
"""
import argparse, csv
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", nargs="+", help="CSV files or one folder")
    p.add_argument("--pattern", default="*.csv"); p.add_argument("-o","--output", default="merged.csv")
    a=p.parse_args()
    files=[]
    for item in a.inputs:
        path=Path(item)
        files.extend(sorted(path.glob(a.pattern)) if path.is_dir() else [path])
    if not files: raise SystemExit("No CSV files found.")
    header=None; total=0
    with open(a.output,"w",newline="",encoding="utf-8") as out:
        writer=None
        for path in files:
            with open(path,newline="",encoding="utf-8-sig") as f:
                reader=csv.reader(f); rows=list(reader)
            if not rows: continue
            if header is None:
                header=rows[0]; writer=csv.writer(out); writer.writerow(header)
            elif rows[0]!=header:
                print(f"Skipped (different header): {path}"); continue
            writer.writerows(rows[1:]); total+=len(rows)-1
            print(f"Added {len(rows)-1} row(s) from {path.name}")
    print(f"Merged {total} data row(s) -> {a.output}")

if __name__=="__main__": main()
