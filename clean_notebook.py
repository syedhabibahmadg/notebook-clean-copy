"""Remove code-cell outputs and execution counts from a notebook copy."""
import argparse
import json
import sys
from pathlib import Path


def clean(notebook):
    if not isinstance(notebook, dict) or notebook.get("nbformat") != 4:
        raise ValueError("expected a version 4 notebook")
    cells = notebook.get("cells")
    if not isinstance(cells, list) or any(not isinstance(cell, dict) for cell in cells):
        raise ValueError("expected an array of cell objects")
    for cell in cells:
        if cell.get("cell_type") == "code":
            cell["outputs"] = []
            cell["execution_count"] = None
    return notebook


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        notebook = clean(json.loads(args.source.read_text(encoding="utf-8-sig")))
        output = json.dumps(notebook, ensure_ascii=False, indent=1, allow_nan=False)
        with args.destination.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(output + "\n")
    except (OSError, ValueError, RecursionError) as error:
        parser.exit(2, f"clean_notebook: {error}\n")
    print(args.destination, file=sys.stdout)


if __name__ == "__main__":
    main()
