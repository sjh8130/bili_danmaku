import binascii
import json
import sys
import time
from pathlib import Path

try:
    import simdjson
except ImportError:
    simdjson = json
import Live_dm_v2_2023_03_23_pb2 as live_dm
from filters import FILTER_WORDS
from google.protobuf.json_format import MessageToDict


def _main() -> None:
    in_path = Path(sys.argv[1]).resolve()
    out_path = Path("Z:\\test.json").resolve()
    # left_pos_cache = 0
    right_pos_cache = 0
    dm_proto = live_dm.Dm()  # ty:ignore[missing-attribute]
    with in_path.open(encoding="utf-8") as F_in, out_path.open("w", encoding="utf-8") as F_out:
        for line in F_in:
            if line.find("dm_v2") == -1:
                continue
            right_pos_cache = len(line)
            try:
                dm_proto.ParseFromString(binascii.a2b_base64(simdjson.loads(line[line.find("{") : right_pos_cache])["dm_v2"]))  # ty: ignore[invalid-argument-type, not-subscriptable]
            except json.JSONDecodeError as err:
                if err.msg == "Extra data":
                    # left_pos_cache = err.pos
                    pass
                if err.msg == "Expecting value":
                    right_pos_cache -= 1
                continue
            if dm_proto.text.strip(" ").strip("\u3000").lower() in FILTER_WORDS or "【" in dm_proto.text or "】" in dm_proto.text or dm_proto.dm_type != live_dm.DmTypeNormal:  # ty:ignore[missing-attribute]
                continue
            itm = MessageToDict(dm_proto)
            itm["text"] = itm["text"].strip()
            F_out.write(json.dumps(itm, ensure_ascii=False, indent=None, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    st = time.time()
    _main()
    et = time.time()
    print("Done,", et - st)
    time.sleep(5)
