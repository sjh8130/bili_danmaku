import dataclasses
from typing import Annotated

import pure_protobuf.annotations as pb_anno
import pure_protobuf.message as pb_msg
from UserInfo_ppb import UserInfo

int32 = int
int64 = int
string = str


@dataclasses.dataclass
class ContributionInfo(pb_msg.BaseMessage):
    grade: Annotated[int, pb_anno.Field(1)] = 0

    def __bool__(self) -> bool:
        return bool(self.grade)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"grade": self.grade}


@dataclasses.dataclass
class ContributionInfoV2(pb_msg.BaseMessage):
    grade: Annotated[int, pb_anno.Field(1)] = 0
    rank_type: Annotated[str, pb_anno.Field(2)] = ""
    text: Annotated[str, pb_anno.Field(3)] = ""

    def __bool__(self) -> bool:
        return bool(self.grade or self.rank_type or self.text)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"grade": self.grade, "rank_type": self.rank_type, "text": self.text}


@dataclasses.dataclass
class ControlInfo(pb_msg.BaseMessage):
    type: Annotated[int, pb_anno.Field(1)] = 0
    text: Annotated[str, pb_anno.Field(2)] = ""
    text_color: Annotated[str, pb_anno.Field(3)] = ""

    def __bool__(self) -> bool:
        return bool(self.type or self.text_color or self.text)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"type": self.type, "text": self.text, "text_color": self.text_color}


@dataclasses.dataclass
class UserAnchorRelation(pb_msg.BaseMessage):
    tail_icon: Annotated[str, pb_anno.Field(1)] = ""
    tail_guide_text: Annotated[str, pb_anno.Field(2)] = ""
    tail_type: Annotated[int, pb_anno.Field(3)] = 0

    def __bool__(self) -> bool:
        return bool(self.tail_icon or self.tail_guide_text or self.tail_type)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"tail_icon": self.tail_icon, "tail_guide_text": self.tail_guide_text, "tail_type": self.tail_type}


@dataclasses.dataclass
class FansMedalInfo(pb_msg.BaseMessage):
    target_id: Annotated[int64, pb_anno.Field(1)] = 0
    medal_level: Annotated[int64, pb_anno.Field(2)] = 0
    medal_name: Annotated[string, pb_anno.Field(3)] = ""
    medal_color: Annotated[int64, pb_anno.Field(4)] = 0
    medal_color_start: Annotated[int64, pb_anno.Field(5)] = 0
    medal_color_end: Annotated[int64, pb_anno.Field(6)] = 0
    medal_color_border: Annotated[int64, pb_anno.Field(7)] = 0
    is_lighted: Annotated[int64, pb_anno.Field(8)] = 0
    guard_level: Annotated[int64, pb_anno.Field(9)] = 0
    special: Annotated[string, pb_anno.Field(10)] = ""
    icon_id: Annotated[int64, pb_anno.Field(11)] = 0
    anchor_roomid: Annotated[int64, pb_anno.Field(12)] = 0
    score: Annotated[int64, pb_anno.Field(13)] = 0

    def __bool__(self) -> bool:
        return bool(
            self.target_id
            or self.medal_level
            or self.medal_name
            or self.medal_color
            or self.medal_color_start
            or self.medal_color_end
            or self.medal_color_border
            or self.is_lighted
            or self.guard_level
            or self.special
            or self.icon_id
            or self.anchor_roomid
            or self.score
        )

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "target_id": self.target_id,
            "medal_level": self.medal_level,
            "medal_name": self.medal_name,
            "medal_color": self.medal_color,
            "medal_color_start": self.medal_color_start,
            "medal_color_end": self.medal_color_end,
            "medal_color_border": self.medal_color_border,
            "is_lighted": self.is_lighted,
            "guard_level": self.guard_level,
            "special": self.special,
            "icon_id": self.icon_id,
            "anchor_roomid": self.anchor_roomid,
            "score": self.score,
        }


@dataclasses.dataclass
class GroupMedalBrief(pb_msg.BaseMessage):
    medal_id: Annotated[int, pb_anno.Field(1)] = 0
    name: Annotated[str, pb_anno.Field(2)] = ""
    is_lighted: Annotated[int, pb_anno.Field(3)] = 0

    def __bool__(self) -> bool:
        return bool(self.medal_id or self.name or self.is_lighted)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"medal_id": self.medal_id, "name": self.name, "is_lighted": self.is_lighted}


@dataclasses.dataclass
class INTERACT_WORD_V2(pb_msg.BaseMessage):
    uid: Annotated[int, pb_anno.Field(1)] = 0
    uname: Annotated[str, pb_anno.Field(2)] = ""
    uname_color: Annotated[str, pb_anno.Field(3)] = ""
    identities: Annotated[list[int], pb_anno.Field(4)] = dataclasses.field(default_factory=list)
    msg_type: Annotated[int, pb_anno.Field(5)] = 0
    roomid: Annotated[int, pb_anno.Field(6)] = 0
    timestamp: Annotated[int, pb_anno.Field(7)] = 0
    score: Annotated[int, pb_anno.Field(8)] = 0
    fans_medal: Annotated[FansMedalInfo, pb_anno.Field(9)] = dataclasses.field(default_factory=FansMedalInfo)
    is_spread: Annotated[int, pb_anno.Field(10)] = 0
    spread_info: Annotated[str, pb_anno.Field(11)] = ""
    contribution: Annotated[ContributionInfo, pb_anno.Field(12)] = dataclasses.field(default_factory=ContributionInfo)
    spread_desc: Annotated[str, pb_anno.Field(13)] = ""
    tail_icon: Annotated[int, pb_anno.Field(14)] = 0
    trigger_time: Annotated[int, pb_anno.Field(15)] = 0
    privilege_type: Annotated[int, pb_anno.Field(16)] = 0
    core_user_type: Annotated[int, pb_anno.Field(17)] = 0
    tail_text: Annotated[str, pb_anno.Field(18)] = ""
    contribution_v2: Annotated[ContributionInfoV2, pb_anno.Field(19)] = dataclasses.field(default_factory=ContributionInfoV2)
    group_medal: Annotated[GroupMedalBrief, pb_anno.Field(20)] = dataclasses.field(default_factory=GroupMedalBrief)
    is_mystery: Annotated[bool, pb_anno.Field(21)] = False
    uinfo: Annotated[UserInfo, pb_anno.Field(22)] = dataclasses.field(default_factory=UserInfo)
    relation_tail: Annotated[UserAnchorRelation, pb_anno.Field(23)] = dataclasses.field(default_factory=UserAnchorRelation)
    control_info: Annotated[ControlInfo, pb_anno.Field(24)] = dataclasses.field(default_factory=ControlInfo)
    from_: Annotated[int, pb_anno.Field(25)] = 0

    @property
    def to_dict(self) -> dict:
        return {
            "contribution": self.contribution.to_dict,
            "contribution_v2": self.contribution_v2.to_dict,
            "control_info": self.control_info.to_dict,
            "core_user_type": self.core_user_type,
            "dmscore": 0,
            "fans_medal": self.fans_medal.to_dict,
            "group_medal": self.group_medal.to_dict,
            "identities": self.identities,
            "is_mystery": self.is_mystery,
            "is_spread": self.is_spread,
            "msg_type": self.msg_type,
            "privilege_type": self.privilege_type,
            "relation_tail": self.relation_tail.to_dict,
            "roomid": self.roomid,
            "score": self.score,
            "spread_desc": self.spread_desc,
            "spread_info": self.spread_info,
            "tail_icon": self.tail_icon,
            "tail_text": self.tail_text,
            "timestamp": self.timestamp,
            "trigger_time": self.trigger_time,
            "uid": self.uid,
            "uinfo": self.uinfo.to_dict,
            "uname": self.uname,
            "uname_color": self.uname_color,
            "from": self.from_,
        }
