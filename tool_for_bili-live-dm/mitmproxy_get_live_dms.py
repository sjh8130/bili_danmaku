import enum
import json
import struct
import sys
import zlib
from decimal import Decimal
from typing import NamedTuple

import brotli
from mitmproxy import http, io
from mitmproxy.exceptions import FlowReadException

HEADER_STRUCT = struct.Struct(">I2H2I")


class AuthReplyCode(enum.IntEnum):
    OK = 0
    TOKEN_ERROR = -101


class ProtoVer(enum.IntEnum):
    NORMAL = 0
    HEARTBEAT = 1
    DEFLATE = 2
    BROTLI = 3


class Operation(enum.IntEnum):
    HANDSHAKE = 0
    HANDSHAKE_REPLY = 1
    HEARTBEAT = 2
    HEARTBEAT_REPLY = 3
    SEND_MSG = 4
    SEND_MSG_REPLY = 5
    DISCONNECT_REPLY = 6
    AUTH = 7
    AUTH_REPLY = 8
    RAW = 9
    PROTO_READY = 10
    PROTO_FINISH = 11
    CHANGE_ROOM = 12
    CHANGE_ROOM_REPLY = 13
    REGISTER = 14
    REGISTER_REPLY = 15
    UNREGISTER = 16
    UNREGISTER_REPLY = 17


class HeaderTuple(NamedTuple):
    pack_len: int
    raw_header_size: int
    protover: int
    operation: Operation
    seq_id: int


def jld(a: str | dict) -> str:
    if isinstance(a, dict):
        return json.dumps(a, ensure_ascii=False, separators=(",", ":"))
    return json.dumps(json.loads(a), ensure_ascii=False, separators=(",", ":"))


def unpack_2(data: bytes) -> list[str]:
    if len(data) <= 16:
        return []
    lst = []
    offset = 0
    try:
        header = HeaderTuple(*HEADER_STRUCT.unpack_from(data, offset))
    except struct.error:
        return []
    while True:
        body = data[offset + header.raw_header_size : offset + header.pack_len]
        lst.append(jld(body.decode("utf-8")))
        offset += header.pack_len
        if offset >= len(data):
            break
        try:
            header = HeaderTuple(*HEADER_STRUCT.unpack_from(data, offset))
        except struct.error:
            break
    return lst


def _parse_business_message(header: HeaderTuple, body: bytes) -> list[str]:
    ret: str = ""
    if header.operation == Operation.HEARTBEAT:  # 2
        return [jld({"cmd": "HEARTBEAT", "data": str(body[16:], "utf-8")})]
    if header.operation == Operation.HEARTBEAT_REPLY:  # 3
        return [jld({"cmd": "HEARTBEAT_REPLY", "popularity": int.from_bytes(body[16:20], "big"), "data": str(body[20:], "utf-8")})]
    if header.operation == Operation.SEND_MSG_REPLY:  # 5
        if header.protover == ProtoVer.BROTLI:
            body = brotli.decompress(body)
            return unpack_2(body)
        if header.protover == ProtoVer.DEFLATE:
            body = zlib.decompress(body)
            return unpack_2(body)
        if header.protover == ProtoVer.NORMAL:
            if len(body) != 0:
                try:
                    ret = jld(body.decode("utf-8"))
                    return [ret]  # ruff:ignore[try-consider-else]
                except Exception as e:  # ruff:ignore[blind-except]
                    print(e)
                    return [repr(body)]
        else:
            ret = repr(body)
    elif header.operation in {Operation.AUTH, Operation.AUTH_REPLY}:  # 7
        ret = jld(body.decode("utf-8"))
    else:
        ret = repr(body)
    return [ret]


def decode_blc(data: bytes) -> list[str]:
    if len(data) <= 16:
        return []
    lst: list = []
    offset = 0
    try:
        header = HeaderTuple(*HEADER_STRUCT.unpack_from(data, offset))
    except struct.error:
        return lst
    if header.operation == Operation.HEARTBEAT:  # 2
        return [jld({"cmd": "HEARTBEAT", "data": str(data[16:], "utf-8")})]
    if header.operation == Operation.HEARTBEAT_REPLY:  # 3
        return [jld({"cmd": "HEARTBEAT_REPLY", "popularity": int.from_bytes(data[16:20], "big"), "data": str(data[20:], "utf-8")})]
    while True:
        body = data[offset + header.raw_header_size : offset + header.pack_len]
        lst += _parse_business_message(header, body)
        offset += header.pack_len
        if offset >= len(data):
            break
        try:
            header = HeaderTuple(*HEADER_STRUCT.unpack_from(data, offset))
        except struct.error:
            break
    return lst


def _main(f: str) -> None:
    with open(f, "rb") as logfile:  # ruff:ignore[builtin-open]
        freader = io.FlowReader(logfile)
        try:  # ruff:ignore[too-many-statements-in-try-clause]
            for frame in freader.stream():
                if isinstance(frame, http.HTTPFlow) and frame.websocket:
                    host = frame.request.headers.get(b"Host", "")
                    cond_1 = "broadcastlv.chat.bilibili.com" in host
                    cond_2 = "live-comet" in host and "chat.bilibili.com" in host
                    if cond_1 or cond_2:
                        pass
                    else:
                        # pass
                        continue
                    print("#####")
                    frame_uuid: str = frame.id
                    room_id: str = json.loads(frame.websocket.messages[0].content[16:])["roomid"]
                    for msg in frame.websocket.messages:
                        # break
                        if msg.from_client:
                            continue
                        # if msg.content:
                        #     pass
                        #     # continue
                        ts = str(int(Decimal(str(msg.timestamp)) * 1_000_000))
                        dms: list[str] = decode_blc(msg.content)
                        if dms in (['{"code":0}'], ['{"code": 0}']):
                            continue
                        if not dms:
                            continue
                        with open(f"{room_id}_{frame_uuid}.jsonl", "a", 2**20, encoding="utf-8") as fp:
                            fp.writelines((ts + dm + "\n") for dm in dms)
                    # print(frame.request.get_state())
                    print(frame)
            # print(f)
            # break
        except FlowReadException as e:
            print(f"Flow file corrupted: {e}")


if __name__ == "__main__":
    for f in sys.argv[1:]:
        _main(f)
