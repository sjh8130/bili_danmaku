import itertools
import json
import sys
import time
from pathlib import Path
from typing import Any, Literal, TypedDict

from tqdm import tqdm

try:
    import simdjson
except ImportError:
    simdjson = json


class one_diff(TypedDict):
    all: list[int]
    diff: list[int | float]
    diff_avg: float | str


_cmd_diff: dict[str, one_diff] = {}


def avg(a: list[int | float]) -> Literal["ERR", "NO_CALC"] | float:
    lenn = len(a)
    if lenn <= 6:
        return "NO_CALC"
    if lenn < 100:
        r = 1
    elif lenn in range(100, 1000):
        r = 3
    elif lenn in range(1000, 10000):
        r = 5
    else:
        r = 10
    return sum(a[r:-r]) / (lenn - r * 2)


def _p2() -> None:
    for v in _cmd_diff.values():
        v["all"] = sorted(set(v["all"]))
    for v in _cmd_diff.values():
        for va, vb in itertools.pairwise(v["all"]):
            v["diff"].append((vb - va) / 1000)
        v["diff_avg"] = avg(v["diff"])
    for v in _cmd_diff.values():
        v["diff"] = sorted(v["diff"])
    with _out_path.open("w", encoding="utf-8") as file_io:
        json.dump(_cmd_diff, file_io, ensure_ascii=False, indent="\t", sort_keys=True)


def _main(in_paths: list[str]) -> None:
    if in_paths == []:
        return
    for in_path_s in in_paths:
        in_path = Path(in_path_s)
        # print(in_path)
        if in_path == _out_path:
            continue
        is_err = False
        with in_path.open(encoding="utf-8") as file_in:
            for lineno, line in enumerate(tqdm(file_in.readlines(), leave=False, desc=in_path.name, bar_format="{desc}{percentage:3.0f}%|{bar}| {n_fmt}->{total_fmt} ")):
                left_pos = line.find("{")
                date_raw = line[:left_pos].replace(".", "")
                date = (date_raw + "0000000000000")[:13] if left_pos else ""
                date = date if date != "0000000000000" else ""
                if date:
                    date = int(date)
                else:
                    continue
                try:
                    l_line: dict[str, Any] = simdjson.loads(line[left_pos:])  # ty: ignore[invalid-assignment]
                except json.JSONDecodeError as e:
                    print(lineno)
                    print(e)
                    if not is_err:
                        print(in_path)
                        is_err = True
                    continue
                cmd = l_line.get("cmd")
                if cmd is None:
                    continue
                if _cmd_diff.get(cmd) is None:
                    _cmd_diff[cmd] = {"all": [], "diff": [], "diff_avg": "NO_VAL"}
                _cmd_diff[cmd]["all"].append(date)


if __name__ == "__main__":
    _in_path = sys.argv[1:]
    _out_path = Path("Z:\\CMD_timer.json")
    _st = time.time()
    _main(_in_path)
    _p2()
    _et = time.time() - _st
    print(f"处理完成，耗时：{_et:.3f}秒")
    time.sleep(5)
