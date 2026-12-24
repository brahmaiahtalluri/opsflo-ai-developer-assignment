"""Usage: python main.py          (type complaints)
          python main.py --file sample_inputs/complaints.txt
          python main.py --list   (show stored records)"""
import json
import sys
from pathlib import Path

from classifier import classify
from database import fetch_all, save


def process(text):
    record = classify(text.strip())
    result = {"id": save(record), **record.to_dict()}
    print(json.dumps(result, indent=4))
    return result


def main():
    if "--list" in sys.argv:
        for row in fetch_all():
            print(row)
    elif "--file" in sys.argv:
        lines = Path(sys.argv[sys.argv.index("--file") + 1]).read_text(encoding="utf-8").splitlines()
        results = [process(line) for line in lines if line.strip()]
        Path("sample_outputs/results.json").write_text(json.dumps(results, indent=4), encoding="utf-8")
    else:
        while True:
            text = input("Enter maintenance complaint (or 'exit'): ").strip()
            if text.lower() == "exit":
                break
            if text:
                process(text)


if __name__ == "__main__":
    main()
