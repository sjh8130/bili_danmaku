import dataclasses
import json
import sys
from decimal import Decimal
from pathlib import Path
from typing import TypedDict

try:
    import simdjson
except ImportError:
    simdjson = json  # ty:ignore[invalid-assignment]


class TYP_FilePackets(TypedDict):
    codec_type: str
    stream_index: int
    pts: int | None
    pts_time: str | None
    dts: int | None
    dts_time: str | None
    duration: int
    duration_time: str
    size: str
    pos: str
    flags: str
    data_hash: str


class TYP_FFProbeFile(TypedDict):
    packets: list[TYP_FilePackets]


@dataclasses.dataclass
class FFProbeFilePackets:
    codec_type: str
    data_hash: str
    dts_time: Decimal
    dts: int
    duration_time: Decimal
    duration: int
    flags: str
    pos: int
    pts_time: Decimal
    pts: int
    size: int
    stream_index: int

    def __init__(self, d: TYP_FilePackets) -> None:
        self.codec_type = d.get("codec_type", "")
        self.data_hash = d.get("data_hash", "")
        self.dts = int(d.get("dts", -1))  # ty:ignore[invalid-argument-type]
        self.dts_time = Decimal(d.get("dts_time", "0"))  # ty:ignore[invalid-argument-type]
        self.duration = int(d.get("duration", -1))
        self.duration_time = Decimal(d.get("duration_time", "0"))
        self.pos = int(d.get("pos", -1))
        self.pts = int(d.get("pts", -1))  # ty:ignore[invalid-argument-type]
        self.pts_time = Decimal(d.get("pts_time", "0"))  # ty:ignore[invalid-argument-type]
        self.size = int(d.get("size", -1))
        self.stream_index = int(d.get("stream_index", -1))


@dataclasses.dataclass
class FFProbeFile:
    packets: list[FFProbeFilePackets]

    def __init__(self, packet_list: TYP_FFProbeFile) -> None:
        if packet_list is None:
            self.packets = []
        self.packets = [FFProbeFilePackets(d) for d in packet_list.get("packets")]  # pyright: ignore[reportArgumentType]

    def __len__(self) -> int:
        return len(self.packets)

    def __getitem__(self, *args, **kwargs) -> FFProbeFilePackets:  # ruff:ignore[missing-type-args]
        return self.packets.__getitem__(*args, **kwargs)


def _main() -> None:
    """FFprobe json[data-hash] to txt."""
    in_path = Path(sys.argv[1])
    with in_path.open(encoding="utf-8") as fp:
        d: FFProbeFile = FFProbeFile(simdjson.load(fp))
    if not d:
        sys.exit()
    switch = False
    if not d.packets:
        return
    for preload, i in enumerate(d.packets):
        if preload >= 150:
            break
        if i.stream_index > 0:
            switch = True
    if switch:
        with (
            in_path.with_suffix(".V.txt").open("w", encoding="utf-8") as f1,
            in_path.with_suffix(".A.txt").open("w", encoding="utf-8") as f2,
        ):
            for i in d.packets:
                if i.stream_index == 0:
                    f1.write(i.data_hash + "\n")
                elif i.stream_index == 1:
                    f2.write(i.data_hash + "\n")
    else:
        with in_path.with_suffix(".txt").open("w", encoding="utf-8") as f:
            for i in d.packets:
                f.write(i.data_hash + "\n")


if __name__ == "__main__":
    _main()
