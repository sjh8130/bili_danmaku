import operator
from collections.abc import Mapping, Sequence
from enum import IntEnum, auto
from typing import Any

try:
    import simdjson as json
except ImportError:
    import json

FALSE_CMP = [0, "", [], False, {}, None, set(), frozenset()]


class OPR(IntEnum):
    EQ = auto()
    "=="
    NEQ = auto()
    "!="
    GT = auto()
    ">"
    LT = auto()
    "<"
    GEQ = auto()
    ">="
    LEQ = auto()
    "<="
    ANY = auto()
    IN = auto()
    NIN = auto()
    "not in"
    IS = auto()
    NIS = auto()
    "not is"
    FALSE_CMP = auto()
    "false compare"


def sort_str_list(s: str, /) -> str:
    """Example: `'1,3,2,4,5'` -> `'1,2,3,4,5'`"""
    if s == "":
        return ""
    if s.count(",") == 0:
        return s
    a: list[int] = [int(item.strip()) for item in s.split(",")]
    b = sorted(set(a))
    return ",".join(str(c) for c in b)


def sort_list_dict[T2](ld: Sequence[Mapping[str, T2]], k1: str = "item_id", k2: str = "name") -> Sequence[Mapping[str, T2]]:
    invalid_values = {0, "0"}
    list_temp = [json.loads(i2) for i2 in sorted(json.dumps(item) for item in ld)]
    items_with_k1 = [item for item in list_temp if item[k1] not in invalid_values]  # ty: ignore[invalid-argument-type, not-subscriptable]
    items_with_k2 = [item for item in list_temp if item[k1] in invalid_values]  # ty: ignore[not-subscriptable, invalid-argument-type]
    items_with_k1.sort(key=operator.itemgetter(k1))  # ty: ignore[no-matching-overload]
    items_with_k2.sort(key=operator.itemgetter(k2))  # ty: ignore[no-matching-overload]
    ld[:] = items_with_k1 + items_with_k2  # ty: ignore[invalid-assignment]
    return items_with_k1 + items_with_k2  # ty: ignore[invalid-explicit-return]


def sort_p6_emoji(ld: list[Mapping[Any, Any]], /) -> list[Mapping[Any, Any]]:
    for i in range(len(ld)):
        if isinstance(ld[i].get("properties"), dict) and isinstance(ld[i]["properties"].get("item_ids"), str):
            ld[i]["properties"]["item_ids"] = sort_str_list(ld[i]["properties"]["item_ids"])
        sort_list_dict(ld[i]["items"])
    return ld


def sort_lc[T](ld: list[T], key: str = "id", reverse: bool = False) -> list[T]:
    """Sort list[class] with `class.{key}`"""
    if key.startswith("_"):
        raise ValueError(f"Security Alert: Accessing private attribute '{key}' is not allowed.")
    getter = operator.attrgetter(key)
    ld.sort(key=getter, reverse=reverse)
    return ld


def sort_ld[T, T2](ld: list[dict[T, T2]], key: str = "id", reverse: bool = False) -> list[dict[T, T2]]:
    """Sort list[dict] with `dict[key]`"""
    ld.sort(key=operator.itemgetter(key), reverse=reverse)
    return ld


def del_keys(d: Mapping[str, Any] | Sequence[Any], k: str, v: Any = None, operator: OPR = OPR.EQ, *, recursive: bool = True, loop_detect: set[int] | None = None) -> None:
    if isinstance(d, dict) and k in d and (type(d[k]) is type(v) or operator in {OPR.IN, OPR.ANY, OPR.FALSE_CMP}):
        match operator:
            case OPR.EQ:
                if d.get(k) == v:
                    d.pop(k)
            case OPR.IN:
                if d.get(k) in v:
                    d.pop(k, None)
            case OPR.FALSE_CMP:
                if d.get(k) in FALSE_CMP:
                    d.pop(k, None)
            case OPR.ANY:
                d.pop(k, None)
            case OPR.GT:
                if isinstance(d[k], (int, float)) and d[k] > v:
                    del d[k]
                else:
                    pass
                    # raise ValueError(f"{d}|{k}|{operator}|{v}")
            case OPR.LT:
                if isinstance(d[k], (int, float)) and d[k] < v:
                    del d[k]
                else:
                    pass
                    # raise ValueError(f"{d}|{k}|{operator}|{v}")
            case OPR.GEQ:
                if isinstance(d[k], (int, float)) and d[k] >= v:
                    del d[k]
                else:
                    pass
                    # raise ValueError(f"{d}|{k}|{operator}|{v}")
            case OPR.LEQ:
                if isinstance(d[k], (int, float)) and d[k] <= v:
                    del d[k]
                else:
                    pass
                    # raise ValueError(f"{d}|{k}|{operator}|{v}")
            case OPR.NEQ:
                if d.get(k) != v:
                    d.pop(k)
            case OPR.NIN:
                if d[k] not in v:
                    d.pop(k)
            case OPR.IS:
                if d.get(k) is v:
                    d.pop(k)
            case OPR.NIS:
                if d.get(k) is not v:
                    d.pop(k)
            case _:
                raise Exception("*ToDo")
    if not recursive:
        return
    if loop_detect is None:
        loop_detect = set()
    if id(d) in loop_detect:
        return
    loop_detect.add(id(d))
    for value in d.values() if isinstance(d, dict) else d:
        if isinstance(value, (dict, list)):
            del_keys(value, k, v, operator, recursive=recursive, loop_detect=loop_detect)
