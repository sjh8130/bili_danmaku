import json
import ssl
import sys
import time
from pathlib import Path
from typing import TypedDict

import requests
from loguru import logger
from tqdm import tqdm

from my_lib.xx_util import OPR, del_keys, sort_list_dict

log = logger.bind(user="X3")
ssl._create_default_https_context = ssl._create_unverified_context  # ruff:ignore[private-member-access]  # ty:ignore[invalid-assignment]
requests.packages.urllib3.disable_warnings()  # ty:ignore[missing-attribute]
config = json.loads(Path("config.json").read_text(encoding="utf-8"))
_A = {**config["ua"], "Connection": "keep-alive", **config["ae"]}
_B = b'{"code":0,"message":"0","ttl":1,"data":{"packages":null}}'
_H = b'{"code":-504,"message":"\xe6\x9c\x8d\xe5\x8a\xa1\xe8\xb0\x83\xe7\x94\xa8\xe8\xb6\x85\xe6\x97\xb6","ttl":1,"data":null}'
_BF = config["bar_format"]
config = config["x3"]
_C: str = config["url"]
_D: Path = Path(config["bp"]).resolve()
z: set = set(config["z"])
_a = 0


class EmoteMeta(TypedDict):
    size: int
    item_id: int
    alias: str
    label_text: str
    label_color: str


class Emote(TypedDict):
    id: int
    package_id: int
    text: str
    url: str
    gif_url: str
    webp_url: str
    mtime: int
    type: int
    meta: EmoteMeta
    expire_time: int


class EmoteMain(TypedDict):
    id: int
    text: str
    url: str
    mtime: int
    type: int
    meta: EmoteMeta
    emote: list[Emote]


def _E(a: requests.Session, b: int | str, c: float) -> bytes:
    global _a
    d = 0
    if b in z:
        return _B
    while d < 10:
        try:
            _a += 1
            f = a.get(_C.format(q=b), headers=_A, verify=False, timeout=20)
            f.raise_for_status()
            if f.content == _H:
                raise requests.HTTPError("-504", response=f)
        except requests.RequestException as e:  # ruff:ignore[unused-variable]
            d += 1
            # log.exception(e)
            time.sleep(c + d)
        except KeyboardInterrupt:
            raise KeyboardInterrupt  # ruff:ignore[raise-without-from-inside-except]
        else:
            return f.content if True else _B
    raise Exception(f"Failed to fetch {b}")


def _F(a: Path, b: EmoteMain) -> bool:
    d = (
        json.dumps(b, ensure_ascii=False, separators=(",", ":"), indent="\t")
        .replace("http://", "https://")
        .replace("https://i1.hdslb.com", "https://i0.hdslb.com")
        .replace("https://i2.hdslb.com", "https://i0.hdslb.com")
    )
    b = json.loads(d)
    e = ""
    if a.is_file():
        e = a.read_text(encoding="utf-8")
        if d == e:
            return False
        c: EmoteMain = json.loads(e)
        if "emote" in c:
            if "emote" not in b:
                b["emote"] = c["emote"]
            else:
                f: set[str] = {json.dumps(x, ensure_ascii=False, sort_keys=True) for x in b["emote"]}
                for g in c["emote"]:
                    h: str = json.dumps(g, ensure_ascii=False, sort_keys=True)
                    if h not in f:
                        b["emote"].append(g)
                        f.add(h)
    if "emote" in b:
        sort_list_dict(b["emote"], "id", "text")
    d = json.dumps(b, ensure_ascii=False, separators=(",", ":"), indent="\t")
    if d == e:
        return False
    a.write_text(d, encoding="utf-8")
    return True


def _G(a: Path, b: str) -> bool:
    """Csv"""
    if b in z or (a.is_file() and b in a.read_text(encoding="utf-8")):
        return False
    with a.open("a", 1048576, "utf-8") as fp:
        fp.write(b)
    return True


def _K(a: int | str, item: EmoteMain) -> bool:
    if a in z:
        return False
    del_keys(item, "suggest", [""])
    del_keys(item, "flags", 0, OPR.ANY)
    del_keys(item, "activity", 0, OPR.ANY)
    del_keys(item, "label", None)
    del_keys(item, "attr", 0)
    del_keys(item, "package_sub_title", "")
    del_keys(item, "ref_mid", 0)
    del_keys(item, "resource_type", 0)
    del_keys(item, "expire_time", 0)
    s1 = _F(_D / f"{a}.json", item)
    s2 = _G(_D / "ids.csv", f"{a},{item['text']}\n")
    return s1 or s2


def _L(*, j: bool = False) -> None:
    a = _N()
    b = 1
    try:
        k = int(sys.argv[2])
    except IndexError:
        k = 0
    c: int = 10500 if not j else k or 1
    d = 10700
    y = range(2450, 3200)
    z = range(6000, 6800)
    y = []
    z = []
    with requests.Session() as e, tqdm(total=d - c + 1, initial=0, bar_format=_BF) as f:
        for g in range(c, d + 1):
            f.set_description(str(g))
            f.update()
            if g in a and not j:
                continue
            if g in y or g in z:
                continue
            time.sleep(b)
            h = _E(e, g, b)
            if h == _B:
                continue
            for i in json.loads(h)["data"]["packages"]:
                if _K(g, i):
                    f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime()):<32}{g:<12}{i['text']:20}")


def _M() -> None:
    a = 1
    if sys.argv[1].lower() in {"main", "0"}:
        return _L()
    if sys.argv[1] in "uU":
        return _L(j=True)
    with requests.Session() as b:
        while True:
            c: str = input("item_id:")
            time.sleep(a)
            d = _E(b, c, a)
            if d == _B or not c.isdigit():
                continue
            for e in json.loads(d)["data"]["packages"]:
                _K(c, e)


def _N() -> list[int]:
    try:
        return sorted({int(b.stem) for b in _D.rglob("*.json")})
    except Exception as e:
        log.exception(e)
        return []


if __name__ == "__main__":
    try:
        if (len(sys.argv)) > 1:
            _M()
        else:
            _L()
    except KeyboardInterrupt:
        pass
    except Exception as e:
        log.exception(e)
    finally:
        log.error(f"📦 {_a}")
