"""Local prompt-size demonstration; not an API benchmark."""
from pathlib import Path
import json

def main():
    root = Path(__file__).resolve().parent
    tasks = json.loads((root / "tasks.json").read_text())
    for task in tasks:
        a = len(task["baseline"].encode("utf-8"))
        b = len(task["compact"].encode("utf-8"))
        print(f'{task["name"]}: {a} -> {b} bytes ({(1-b/a)*100:.1f}% reduction)')

if __name__ == "__main__":
    main()
