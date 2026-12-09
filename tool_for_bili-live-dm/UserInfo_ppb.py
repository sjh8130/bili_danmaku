import dataclasses
from typing import Annotated

import pure_protobuf.annotations as pb_anno
import pure_protobuf.message as pb_msg

int32 = int
int64 = int
string = str
_o1 = (0, -1)


@dataclasses.dataclass
class UserInfoAnon(pb_msg.BaseMessage):
    type: Annotated[int, pb_anno.Field(1)] = 0
    anon_uid: Annotated[string, pb_anno.Field(2)] = ""
    anon_key_ver: Annotated[str, pb_anno.Field(3)] = ""
    uinfo_cipher: Annotated[str, pb_anno.Field(4)] = ""
    masked: Annotated[bool, pb_anno.Field(5)] = False

    def __bool__(self) -> bool:
        return bool(self.type or self.anon_uid or self.anon_key_ver or self.uinfo_cipher or self.masked)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "type": self.type,
            "anon_uid": self.anon_uid,
            "anon_key_ver": self.anon_key_ver,
            "uinfo_cipher": self.uinfo_cipher,
            "masked": self.masked,
        }


@dataclasses.dataclass
class UserInfoGuardLeader(pb_msg.BaseMessage):
    is_guard_leader: Annotated[bool, pb_anno.Field(1)] = False

    def __bool__(self) -> bool:
        return bool(self.is_guard_leader)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"is_guard_leader": self.is_guard_leader}


@dataclasses.dataclass
class UserInfoUserHeadFrame(pb_msg.BaseMessage):
    id: Annotated[int, pb_anno.Field(1)] = 0
    frame_img: Annotated[str, pb_anno.Field(2)] = ""

    def __bool__(self) -> bool:
        return bool(self.id or self.frame_img)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"id": self.id, "frame_img": self.frame_img}


@dataclasses.dataclass
class UserInfoGuard(pb_msg.BaseMessage):
    level: Annotated[int, pb_anno.Field(1)] = 0
    expired_str: Annotated[str, pb_anno.Field(2)] = ""

    def __bool__(self) -> bool:
        return bool(self.level or self.expired_str)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"level": self.level, "expired_str": self.expired_str}


@dataclasses.dataclass
class UserInfoTitle(pb_msg.BaseMessage):
    old_title_css_id: Annotated[str, pb_anno.Field(1)] = ""
    title_css_id: Annotated[str, pb_anno.Field(2)] = ""

    def __bool__(self) -> bool:
        return bool(self.old_title_css_id or self.title_css_id)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"old_title_css_id": self.old_title_css_id, "title_css_id": self.title_css_id}


@dataclasses.dataclass
class UserInfoWealth(pb_msg.BaseMessage):
    level: Annotated[int, pb_anno.Field(1)] = 0
    dm_icon_key: Annotated[str, pb_anno.Field(2)] = ""

    def __bool__(self) -> bool:
        return bool(self.level or self.dm_icon_key)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"level": self.level, "dm_icon_key": self.dm_icon_key}


@dataclasses.dataclass
class UserInfoMedal(pb_msg.BaseMessage):
    name: Annotated[string, pb_anno.Field(1)] = ""
    level: Annotated[int64, pb_anno.Field(2)] = 0
    color_start: Annotated[int64, pb_anno.Field(3)] = 0
    color_end: Annotated[int64, pb_anno.Field(4)] = 0
    color_border: Annotated[int64, pb_anno.Field(5)] = 0
    color: Annotated[int64, pb_anno.Field(6)] = 0
    id: Annotated[int64, pb_anno.Field(7)] = 0
    typ: Annotated[int, pb_anno.Field(8)] = 0
    is_light: Annotated[int64, pb_anno.Field(9)] = 0
    ruid: Annotated[int64, pb_anno.Field(10)] = 0
    guard_level: Annotated[int64, pb_anno.Field(11)] = 0
    score: Annotated[int64, pb_anno.Field(12)] = 0
    guard_icon: Annotated[string, pb_anno.Field(13)] = ""
    honor_icon: Annotated[string, pb_anno.Field(14)] = ""
    v2_medal_color_start: Annotated[string, pb_anno.Field(15)] = ""
    v2_medal_color_end: Annotated[string, pb_anno.Field(16)] = ""
    v2_medal_color_border: Annotated[string, pb_anno.Field(17)] = ""
    v2_medal_color_text: Annotated[string, pb_anno.Field(18)] = ""
    v2_medal_color_level: Annotated[string, pb_anno.Field(19)] = ""
    user_receive_count: Annotated[int64, pb_anno.Field(20)] = 0

    def __bool__(self) -> bool:
        return bool(
            self.name
            or self.level
            or self.color_start
            or self.color_end
            or self.color_border
            or self.color
            or self.id
            or self.typ
            or self.is_light
            or self.ruid
            or self.guard_level
            or self.score
            or self.guard_icon
            or self.honor_icon
            or self.v2_medal_color_start
            or self.v2_medal_color_end
            or self.v2_medal_color_border
            or self.v2_medal_color_text
            or self.v2_medal_color_level
            or self.user_receive_count
        )

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "name": self.name,
            "level": self.level,
            "color_start": self.color_start,
            "color_end": self.color_end,
            "color_border": self.color_border,
            "color": self.color,
            "id": self.id,
            "typ": self.typ,
            "is_light": self.is_light,
            "ruid": self.ruid,
            "guard_level": self.guard_level,
            "score": self.score,
            "guard_icon": self.guard_icon,
            "honor_icon": self.honor_icon,
            "v2_medal_color_start": self.v2_medal_color_start,
            "v2_medal_color_end": self.v2_medal_color_end,
            "v2_medal_color_border": self.v2_medal_color_border,
            "v2_medal_color_text": self.v2_medal_color_text,
            "v2_medal_color_level": self.v2_medal_color_level,
            "user_receive_count": self.user_receive_count,
        }


@dataclasses.dataclass
class AccountInfo(pb_msg.BaseMessage):
    name: Annotated[str, pb_anno.Field(1)] = ""
    face: Annotated[str, pb_anno.Field(2)] = ""

    def __bool__(self) -> bool:
        return bool(self.name or self.face)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"name": self.name, "face": self.face}


@dataclasses.dataclass
class RiskCtrlInfo(pb_msg.BaseMessage):
    name: Annotated[str, pb_anno.Field(1)] = ""
    face: Annotated[str, pb_anno.Field(2)] = ""

    def __bool__(self) -> bool:
        return bool(self.name or self.face)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"name": self.name, "face": self.face}


@dataclasses.dataclass
class OfficialInfo(pb_msg.BaseMessage):
    role: Annotated[int, pb_anno.Field(1)] = 0
    title: Annotated[str, pb_anno.Field(2)] = ""
    desc: Annotated[str, pb_anno.Field(3)] = ""
    type: Annotated[int, pb_anno.Field(4)] = 0

    def __bool__(self) -> bool:
        return bool(self.role or self.title or self.desc or self.type not in _o1)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"role": self.role, "title": self.title, "desc": self.desc, "type": self.type}


@dataclasses.dataclass
class UserInfoBase(pb_msg.BaseMessage):
    name: Annotated[string, pb_anno.Field(1)] = ""
    face: Annotated[string, pb_anno.Field(2)] = ""
    name_color: Annotated[int32, pb_anno.Field(3)] = 0
    is_mystery: Annotated[bool, pb_anno.Field(4)] = False
    risk_ctrl_info: Annotated[RiskCtrlInfo, pb_anno.Field(5)] = dataclasses.field(default_factory=RiskCtrlInfo)
    origin_info: Annotated[AccountInfo, pb_anno.Field(6)] = dataclasses.field(default_factory=AccountInfo)
    official_info: Annotated[OfficialInfo, pb_anno.Field(7)] = dataclasses.field(default_factory=OfficialInfo)
    name_color_str: Annotated[string, pb_anno.Field(8)] = ""

    @property
    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "face": self.face,
            "name_color": self.name_color,
            "name_color_str": self.name_color_str,
            "is_mystery": self.is_mystery,
            "origin_info": self.origin_info.to_dict,
            "risk_ctrl_info": self.risk_ctrl_info.to_dict,
            "official_info": self.official_info.to_dict,
        }


@dataclasses.dataclass
class UserInfo(pb_msg.BaseMessage):
    uid: Annotated[int, pb_anno.Field(1)] = 0
    base: Annotated[UserInfoBase, pb_anno.Field(2)] = dataclasses.field(default_factory=UserInfoBase)
    medal: Annotated[UserInfoMedal, pb_anno.Field(3)] = dataclasses.field(default_factory=UserInfoMedal)
    wealth: Annotated[UserInfoWealth, pb_anno.Field(4)] = dataclasses.field(default_factory=UserInfoWealth)
    title: Annotated[UserInfoTitle, pb_anno.Field(5)] = dataclasses.field(default_factory=UserInfoTitle)
    guard: Annotated[UserInfoGuard, pb_anno.Field(6)] = dataclasses.field(default_factory=UserInfoGuard)
    uhead_frame: Annotated[UserInfoUserHeadFrame, pb_anno.Field(7)] = dataclasses.field(default_factory=UserInfoUserHeadFrame)
    guard_leader: Annotated[UserInfoGuardLeader, pb_anno.Field(8)] = dataclasses.field(default_factory=UserInfoGuardLeader)
    anon: Annotated[UserInfoAnon, pb_anno.Field(9)] = dataclasses.field(default_factory=UserInfoAnon)

    @property
    def to_dict(self) -> dict:
        return {
            "uid": self.uid,
            "base": self.base.to_dict,
            "medal": self.medal.to_dict,
            "wealth": self.wealth.to_dict,
            "title": self.title.to_dict,
            "guard": self.guard.to_dict,
            "uhead_frame": self.uhead_frame.to_dict,
            "guard_leader": self.guard_leader.to_dict,
            "anon": self.anon.to_dict,
        }
