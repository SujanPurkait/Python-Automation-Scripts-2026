"""Convert the first (or a named) sheet of an Excel file to CSV.
Requires: pip install openpyxl

Example:
    python excel_to_csv.py data.xlsx -o data.csv
"""
import argparse, csv
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input"); p.add_argument("-o","--output"); p.add_argument("--sheet")
    a=p.parse_args()
    try:
        from openpyxl import load_workbook
    except ImportError:
        raise SystemExit("Install dependency first: pip install openpyxl")
    wb=load_workbook(a.input, read_only=True, data_only=True)
    ws=wb[a.sheet] if a.sheet else wb.active
    output=a.output or str(Path(a.input).with_suffix(".csv"))
    rows=0
    with open(output,"w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f)
        for row in ws.iter_rows(values_only=True):
            writer.writerow(["" if v is None else v for v in row]); rows+=1
    print(f"Saved {rows} row(s) from sheet '{ws.title}' -> {output}")

if __name__=="__main__": main()
