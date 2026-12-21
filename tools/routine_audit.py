"""Analyze a user-exported CSV with name,runs,usage columns."""
import argparse
import csv

def audit(rows):
    data = [(r["name"], int(r["runs"]), float(r["usage"])) for r in rows]
    if any(runs < 0 or usage < 0 for _, runs, usage in data):
        raise ValueError("Usage and runs must be nonnegative")
    total = sum(x[2] for x in data)
    return [(name, runs, usage, 100*usage/total if total else 0)
            for name,runs,usage in sorted(data,key=lambda x:x[2],reverse=True)]

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("csv")
    args=p.parse_args()
    with open(args.csv,newline="",encoding="utf-8") as f:
        for name,runs,usage,share in audit(csv.DictReader(f)):
            print(f"{name}: {runs} runs, {usage:g} usage units, {share:.1f}% of total")
