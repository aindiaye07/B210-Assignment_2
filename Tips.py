"""
compute_minmax_from_tips.py

Reads the 'size' column from a tips.csv file and computes the minimum and maximum
using explicit conditional updates (no pandas, no built-in min/max on lists).

Usage:
    python compute_minmax_from_tips.py [--input PATH] [--out PATH]

By default it uses:
    C:\Users\Aissatou Ndiaye\Downloads\tips.csv

If --out is provided, the results are written to that file (two lines: min=..., max=...)
"""
import csv
import argparse
from pathlib import Path

DEFAULT_CSV = Path(r"C:\Users\Aissatou Ndiaye\Downloads\tips.csv")


def compute_min_max(csv_path):
    min_size = None
    max_size = None
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or 'size' not in reader.fieldnames:
            raise ValueError("CSV does not contain 'size' column")
        for row in reader:
            s = row.get('size')
            if s is None:
                continue
            s = s.strip()
            if s == '':
                continue
            try:
                sval = int(s)
            except ValueError:
                # skip bad values
                continue
            # conditional updates
            if min_size is None or sval < min_size:
                min_size = sval
            if max_size is None or sval > max_size:
                max_size = sval
    return min_size, max_size


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', '-i', default=str(DEFAULT_CSV), help='Path to the tips.csv file')
    parser.add_argument('--out', '-o', default=None, help='Optional output file to save results')
    args = parser.parse_args()

    csvp = Path(args.input)
    if not csvp.exists():
        print(f"Input file not found: {csvp}")
        raise SystemExit(2)

    mn, mx = compute_min_max(csvp)
    if mn is None and mx is None:
        result_lines = ["No valid integer 'size' values found"]
    else:
        result_lines = [f"min={mn}", f"max={mx}"]

    if args.out:
        outp = Path(args.out)
        outp.write_text('\n'.join(result_lines) + '\n', encoding='utf-8')
        print(f"Wrote results to {outp}")
    else:
        print('\n'.join(result_lines))
        Overview of Data​
min = 1
max = 6
