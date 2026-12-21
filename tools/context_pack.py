"""Build a reusable context packet from explicit user-provided fields."""
import argparse
import json

FIELDS=("objective","constraints","facts","open_questions","next_action")
def pack(data):
    return "\n\n".join(f"## {key.replace('_',' ').title()}\n{data.get(key,'Not supplied')}" for key in FIELDS)

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("json_file")
    args=p.parse_args()
    with open(args.json_file,encoding="utf-8") as f:
        print(pack(json.load(f)))
