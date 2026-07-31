import operator
from collections.abc import Mapping, Sequence
from enum import IntEnum, auto
from typing import Any, TypeVar

try:
    import simdjson as json
except ImportError:
    import json

FALSE_CMP = [0, "", [], False, {}, None, set(), frozenset()]
_T = TypeVar("_T")
_T2 = TypeVar("_T2")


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


def sort_list_dict(ld: Sequence[Mapping[str, _T2]], k1: str = "item_id", k2: str = "name") -> Sequence[Mapping[str, _T2]]:
    invalid_values = {0, "0"}
    list_temp = [json.loads(i2) for i2 in sorted(json.dumps(item) for item in ld)]
    items_with_k1 = [item for item in list_temp if item[k1] not in invalid_values]
    items_with_k2 = [item for item in list_temp if item[k1] in invalid_values]
    items_with_k1.sort(key=operator.itemgetter(k1))
    items_with_k2.sort(key=operator.itemgetter(k2))
    ld[:] = items_with_k1 + items_with_k2  # pyright: ignore[reportIndexIssue]  # ty:ignore[invalid-assignment]
    return items_with_k1 + items_with_k2


def sort_p6_emoji(ld: list[Mapping[Any, Any]], /) -> list[Mapping[Any, Any]]:
    for i in range(len(ld)):
        if isinstance(ld[i].get("properties"), dict) and isinstance(ld[i]["properties"].get("item_ids"), str):
            ld[i]["properties"]["item_ids"] = sort_str_list(ld[i]["properties"]["item_ids"])
        sort_list_dict(ld[i]["items"])
    return ld


def sort_lc(ld: list[_T], key: str = "id", reverse: bool = False) -> list[_T]:
    """Sort list[class] with `class.{key}`"""
    if key.startswith("_"):
        raise ValueError(f"Security Alert: Accessing private attribute '{key}' is not allowed.")
    getter = operator.attrgetter(key)
    ld.sort(key=getter, reverse=reverse)
    return ld


def sort_ld(ld: list[dict[_T, _T2]], key: str = "id", reverse: bool = False) -> list[dict[_T, _T2]]:
    """Sort list[dict] with `dict[key]`"""
    ld.sort(key=operator.itemgetter(key), reverse=reverse)
    return ld


def del_keys(d: Mapping[str, Any] | Sequence[Any], k: str, v: Any = None, operator: OPR = OPR.EQ, *, recursive: bool = True, loop_detect: set[int] | None = None) -> None:
    if isinstance(d, dict) and k in d and (type(d[k]) is type(v) or operator in {OPR.IN, OPR.ANY, OPR.FALSE_CMP}):  # ty:ignore[invalid-argument-type]
        match operator:
            case OPR.EQ:
                if d.get(k) == v:
                    d.pop(k)  # ty:ignore[invalid-argument-type]
            case OPR.IN:
                if d.get(k) in v:
                    d.pop(k, None)
            case OPR.FALSE_CMP:
                if d.get(k) in FALSE_CMP:
                    d.pop(k, None)
            case OPR.ANY:
                d.pop(k, None)
            case OPR.GT:
                if isinstance(d[k], (int, float)) and d[k] > v:  # ty:ignore[invalid-argument-type]
                    del d[k]  # ty:ignore[not-subscriptable]
                else:
                    pass
                    # raise ValueError(f"{d}|{k}|{operator}|{v}")
            case OPR.LT:
                if isinstance(d[k], (int, float)) and d[k] < v:  # ty:ignore[invalid-argument-type]
                    del d[k]  # ty:ignore[not-subscriptable]
                else:
                    pass
                    # raise ValueError(f"{d}|{k}|{operator}|{v}")
            case OPR.GEQ:
                if isinstance(d[k], (int, float)) and d[k] >= v:  # ty:ignore[invalid-argument-type]
                    del d[k]  # ty:ignore[not-subscriptable]
                else:
                    pass
                    # raise ValueError(f"{d}|{k}|{operator}|{v}")
            case OPR.LEQ:
                if isinstance(d[k], (int, float)) and d[k] <= v:  # ty:ignore[invalid-argument-type]
                    del d[k]  # ty:ignore[not-subscriptable]
                else:
                    pass
                    # raise ValueError(f"{d}|{k}|{operator}|{v}")
            case OPR.NEQ:
                if d.get(k) != v:
                    d.pop(k)  # ty:ignore[invalid-argument-type]
            case OPR.NIN:
                if d[k] not in v:  # ty:ignore[invalid-argument-type]
                    d.pop(k)  # ty:ignore[invalid-argument-type]
            case OPR.IS:
                if d.get(k) is v:
                    d.pop(k)  # ty:ignore[invalid-argument-type]
            case OPR.NIS:
                if d.get(k) is not v:
                    d.pop(k)  # ty:ignore[invalid-argument-type]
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
            del_keys(value, k, v, operator, recursive=recursive, loop_detect=loop_detect)  # ty:ignore[invalid-argument-type]


def replace_str(d: Mapping[Any, Any] | list[str], old: str, new: str, count: int = -1, *, recursive: bool = True) -> None:
    if not isinstance(d, (dict, list)):
        return
    if not recursive:
        if isinstance(d, dict):
            for key, val in d.items():
                if isinstance(val, str):
                    d[key] = val.replace(old, new, count)
        elif isinstance(d, list):
            for index, val in enumerate(d):
                if isinstance(val, str):
                    d[index] = val.replace(old, new, count)  # ty:ignore[invalid-assignment]
        return
    if isinstance(d, dict):
        for key, val in d.items():
            if isinstance(val, str):
                d[key] = val.replace(old, new, count)
            elif isinstance(val, (dict, list)):
                replace_str(val, old, new, count, recursive=recursive)
    elif isinstance(d, list):
        for index, val in enumerate(d):
            if isinstance(val, str):
                d[index] = d[index].replace(old, new, count)  # ty:ignore[invalid-assignment]
            elif isinstance(val, (dict, list)):
                replace_str(val, old, new, count, recursive=recursive)  # ty:ignore[invalid-argument-type]


def replace_str_regexp(d: Mapping[Any, Any] | list[str], old: str, new: str, count: int = -1, *, recursive: bool = True) -> None:
    if not isinstance(d, (dict, list)):
        return
    if not recursive:
        if isinstance(d, dict):
            for key, val in d.items():
                if isinstance(val, str):
                    d[key] = val.replace(old, new, count)
        elif isinstance(d, list):
            for index, val in enumerate(d):
                if isinstance(val, str):
                    d[index] = val.replace(old, new, count)  # ty:ignore[invalid-assignment]
        return
    if isinstance(d, dict):
        for key, val in d.items():
            if isinstance(val, str):
                d[key] = val.replace(old, new, count)
            elif isinstance(val, (dict, list)):
                replace_str_regexp(val, old, new, count, recursive=recursive)
    elif isinstance(d, list):
        for index, val in enumerate(d):
            if isinstance(val, str):
                d[index] = d[index].replace(old, new, count)  # ty:ignore[invalid-assignment]
            elif isinstance(val, (dict, list)):
                replace_str_regexp(val, old, new, count, recursive=recursive)  # ty:ignore[invalid-argument-type]
