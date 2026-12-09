import base64
import json
import sys
import time
from decimal import Decimal
from pathlib import Path
from typing import Any

from INTERACT_WORD_V2_ppb import INTERACT_WORD_V2
from SEND_GIFT_V2_ppb import SEND_GIFT_V2
from tqdm import tqdm

try:
    import simdjson
except ImportError:
    simdjson = json


def downgrade(itm: dict[str, Any], timestamp: Decimal, str_itm: str) -> str:
    if itm == {"code": 0}:
        return ""
    cmd: str = itm.get("cmd", "")
    if not cmd:
        tqdm.write(f"No CMD{str_itm}".strip())
        return str(int(timestamp * 1000)) + str_itm
    data: dict = itm.get("data")  # ty: ignore[invalid-assignment]
    if not data:
        if cmd not in {"PREPARING", "LIVE", "SYS_MSG", "DANMU_MSG", "RING_STATUS_CHANGE_V2", "CHANGE_ROOM_INFO"}:
            tqdm.write(f"No DATA{str_itm}".strip())
        return str(int(timestamp * 1000)) + str_itm
    match cmd:
        case "SEND_GIFT_V2":
            dd = SEND_GIFT_V2.loads(base64.b64decode(data["pb"])).to_dict
            return str(int(timestamp * 1000)) + json.dumps({"cmd": "SEND_GIFT", "data": dd}, ensure_ascii=False, separators=(",", ":")) + "\n"
        case "INTERACT_WORD_V2":
            dd = INTERACT_WORD_V2.loads(base64.b64decode(data["pb"])).to_dict
            dd["dmscore"] = data.get("dmscore", 0)
            return str(int(timestamp * 1000)) + json.dumps({"cmd": "INTERACT_WORD", "data": dd}, ensure_ascii=False, separators=(",", ":")) + "\n"
        case _:
            return str(int(timestamp * 1000)) + str_itm


def _main(in_path: Path) -> None:
    in_path = Path(in_path)
    with in_path.open(encoding="utf-8") as input_file:
        a: list[str] = input_file.readlines()
    with in_path.with_suffix(".downg.jsonl").open("a", 50 * 2**20, "utf-8") as output_file:
        for line in tqdm(a, leave=False, desc=in_path.name, position=1):
            pos = line.find("{")
            str_itm = line[pos:]
            timestamp = line[:pos]
            timestamp_f: Decimal
            match len(timestamp):
                case 13:
                    timestamp_f = Decimal(timestamp) / 1_000
                case 16:
                    timestamp_f = Decimal(timestamp) / 1_000_000
                case 19:
                    timestamp_f = Decimal(timestamp) / 1_000_000_000
                case _:
                    timestamp_f = Decimal(timestamp)
            itm: dict = simdjson.loads(str_itm)  # ty: ignore[invalid-assignment]
            ret = downgrade(itm, timestamp_f, str_itm)
            output_file.write(ret)


if __name__ == "__main__":
    _in_path = sys.argv[1:]
    _out_path = Path("Z:\\CMD_count.json")
    _st = time.time()
    for file in tqdm(sys.argv[1:], leave=False, position=0):
        _main(file)
    _et = time.time() - _st
    print(f"处理完成，耗时：{_et:.3f}秒")
    time.sleep(5)
