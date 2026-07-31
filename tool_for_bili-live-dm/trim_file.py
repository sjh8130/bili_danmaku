import json
import sys
from pathlib import Path

try:
    import simdjson
except ImportError:
    simdjson = json  # ty:ignore[invalid-assignment]


def _trim_file(in_path: str) -> None:
    with Path(in_path).open(encoding="utf-8") as input_file, Path(in_path).with_suffix(".TRIM.jsonl").open("a", 1048576, "utf-8") as out_file:
        for line in input_file:
            # if any(keyword in line for keyword in _SKIP_KEYWORDS):
            #     continue
            left_pos = line.find("{")
            date_raw = line[:left_pos].replace(".", "")
            date = (date_raw + "0000000000000")[:13] if left_pos else ""
            date = date if date != "0000000000000" else ""
            x = simdjson.loads(line[left_pos:])
            out_file.write(date + json.dumps(x, ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    files_to_process = sys.argv[1:]
    for file in files_to_process:
        _trim_file(file)
