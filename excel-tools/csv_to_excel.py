"""Convert a CSV file to an Excel .xlsx workbook. Requires: pip install openpyxl

Example:
    python csv_to_excel.py data.csv -o data.xlsx
"""
import argparse, csv
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input"); p.add_argument("-o","--output")
    p.add_argument("--sheet", default="Sheet1")
    a=p.parse_args()
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font
    except ImportError:
        raise SystemExit("Install dependency first: pip install openpyxl")
    output=a.output or str(Path(a.input).with_suffix(".xlsx"))
    wb=Workbook(); ws=wb.active; ws.title=a.sheet
    with open(a.input, newline="", encoding="utf-8-sig") as f:
        rows=list(csv.reader(f))
    for row in rows: ws.append(row)
    if rows:
        for cell in ws[1]: cell.font=Font(bold=True)
        ws.freeze_panes="A2"
        for col in ws.columns:
            width=min(50, max(len(str(c.value or "")) for c in col)+2)
            ws.column_dimensions[col[0].column_letter].width=width
    wb.save(output)
    print(f"Saved {len(rows)} row(s) -> {output}")

if __name__=="__main__": main()
