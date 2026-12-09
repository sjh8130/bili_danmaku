import dataclasses
from typing import Annotated

import pure_protobuf.annotations as pb_anno
import pure_protobuf.message as pb_msg
from UserInfo_ppb import UserInfo

int32 = int
int64 = int
string = str


@dataclasses.dataclass
class FileConfItem(pb_msg.BaseMessage):
    mp4: Annotated[str, pb_anno.Field(1)] = ""
    mp4_md5: Annotated[str, pb_anno.Field(2)] = ""
    mp4_json: Annotated[str, pb_anno.Field(3)] = ""
    mp4_crc32: Annotated[int, pb_anno.Field(4)] = 0
    mp4_file_size: Annotated[int, pb_anno.Field(5)] = 0

    def __bool__(self) -> bool:
        return bool(self.mp4 or self.mp4_md5 or self.mp4_json or self.mp4_crc32 or self.mp4_file_size)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "mp4": self.mp4,
            "mp4_md5": self.mp4_md5,
            "mp4_json": self.mp4_json,
            "mp4_crc32": self.mp4_crc32,
            "mp4_file_size": self.mp4_file_size,
        }


@dataclasses.dataclass
class H265Conf(pb_msg.BaseMessage):
    horizontal_mp4: Annotated[FileConfItem, pb_anno.Field(1)] = dataclasses.field(default_factory=FileConfItem)
    vertical_mp4: Annotated[FileConfItem, pb_anno.Field(2)] = dataclasses.field(default_factory=FileConfItem)

    def __bool__(self) -> bool:
        return bool(self.horizontal_mp4 or self.vertical_mp4)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"horizontal_mp4": self.horizontal_mp4.to_dict, "vertical_mp4": self.vertical_mp4.to_dict}


@dataclasses.dataclass
class EffectConfigItem(pb_msg.BaseMessage):
    type: Annotated[int, pb_anno.Field(1)] = 0
    web_svga: Annotated[string, pb_anno.Field(2)] = ""
    horizontal_svga: Annotated[string, pb_anno.Field(3)] = ""
    vertical_svga: Annotated[string, pb_anno.Field(4)] = ""
    web_mp4: Annotated[string, pb_anno.Field(5)] = ""
    web_mp4_json: Annotated[string, pb_anno.Field(6)] = ""
    horizontal_mp4: Annotated[string, pb_anno.Field(7)] = ""
    vertical_mp4: Annotated[string, pb_anno.Field(8)] = ""
    id: Annotated[int64, pb_anno.Field(9)] = 0
    plan_platform: Annotated[list[int], pb_anno.Field(10)] = dataclasses.field(default_factory=list)
    bind_gift_ids: Annotated[list[int], pb_anno.Field(11)] = dataclasses.field(default_factory=list)
    web_mp4_md5: Annotated[string, pb_anno.Field(12)] = ""
    horizontal_mp4_md5: Annotated[string, pb_anno.Field(13)] = ""
    vertical_mp4_md5: Annotated[string, pb_anno.Field(14)] = ""
    web_mp4_crc32: Annotated[int64, pb_anno.Field(15)] = 0
    horizontal_mp4_crc32: Annotated[int64, pb_anno.Field(16)] = 0
    vertical_mp4_crc32: Annotated[int64, pb_anno.Field(17)] = 0
    web_mp4_file_size: Annotated[int64, pb_anno.Field(18)] = 0
    horizontal_mp4_file_size: Annotated[int64, pb_anno.Field(19)] = 0
    vertical_mp4_file_size: Annotated[int64, pb_anno.Field(20)] = 0
    h265_conf: Annotated[H265Conf, pb_anno.Field(21)] = dataclasses.field(default_factory=H265Conf)

    def __bool__(self) -> bool:
        return bool(
            self.type
            or self.web_svga
            or self.horizontal_svga
            or self.vertical_svga
            or self.web_mp4
            or self.web_mp4_json
            or self.horizontal_mp4
            or self.vertical_mp4
            or self.id
            or self.plan_platform
            or self.bind_gift_ids
            or self.web_mp4_md5
            or self.horizontal_mp4_md5
            or self.vertical_mp4_md5
            or self.web_mp4_crc32
            or self.horizontal_mp4_crc32
            or self.vertical_mp4_crc32
            or self.web_mp4_file_size
            or self.horizontal_mp4_file_size
            or self.vertical_mp4_file_size
            or self.h265_conf
        )

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "type": self.type,
            "web_svga": self.web_svga,
            "horizontal_svga": self.horizontal_svga,
            "vertical_svga": self.vertical_svga,
            "web_mp4": self.web_mp4,
            "web_mp4_json": self.web_mp4_json,
            "horizontal_mp4": self.horizontal_mp4,
            "vertical_mp4": self.vertical_mp4,
            "id": self.id,
            "plan_platform": self.plan_platform,
            "bind_gift_ids": self.bind_gift_ids,
            "web_mp4_md5": self.web_mp4_md5,
            "horizontal_mp4_md5": self.horizontal_mp4_md5,
            "vertical_mp4_md5": self.vertical_mp4_md5,
            "web_mp4_crc32": self.web_mp4_crc32,
            "horizontal_mp4_crc32": self.horizontal_mp4_crc32,
            "vertical_mp4_crc32": self.vertical_mp4_crc32,
            "web_mp4_file_size": self.web_mp4_file_size,
            "horizontal_mp4_file_size": self.horizontal_mp4_file_size,
            "vertical_mp4_file_size": self.vertical_mp4_file_size,
            "h265_conf": self.h265_conf.to_dict,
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
        return {
            "medal_id": self.medal_id,
            "name": self.name,
            "is_lighted": self.is_lighted,
        }


@dataclasses.dataclass
class WealthInfo(pb_msg.BaseMessage):
    level: Annotated[int, pb_anno.Field(1)] = 0

    def __bool__(self) -> bool:
        return bool(self.level)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"level": self.level}


@dataclasses.dataclass
class GiftMaterialSnapShot(pb_msg.BaseMessage):
    img_basic: Annotated[str, pb_anno.Field(1)] = ""
    webp: Annotated[str, pb_anno.Field(2)] = ""
    effect_id: Annotated[int, pb_anno.Field(3)] = 0
    has_imaged_gift: Annotated[int, pb_anno.Field(4)] = 0
    img_gif: Annotated[str, pb_anno.Field(5)] = ""

    def __bool__(self) -> bool:
        return bool(self.img_basic or self.webp or self.effect_id or self.has_imaged_gift or self.img_gif)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "img_basic": self.img_basic,
            "webp": self.webp,
            "effect_id": self.effect_id,
            "has_imaged_gift": self.has_imaged_gift,
            "img_gif": self.img_gif,
        }


@dataclasses.dataclass
class ReceiveUserInfo(pb_msg.BaseMessage):
    uname: Annotated[str, pb_anno.Field(1)] = ""
    uid: Annotated[int, pb_anno.Field(2)] = 0

    def __bool__(self) -> bool:
        return bool(self.uid or self.uname)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "uname": self.uname,
            "uid": self.uid,
        }


@dataclasses.dataclass
class BagGiftInfo(pb_msg.BaseMessage):
    show_price: Annotated[int, pb_anno.Field(1)] = 0
    price_for_show: Annotated[int, pb_anno.Field(2)] = 0

    def __bool__(self) -> bool:
        return bool(self.show_price or self.price_for_show)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"show_price": self.show_price, "price_for_show": self.price_for_show}


@dataclasses.dataclass
class FaceEffectV2(pb_msg.BaseMessage):
    id: Annotated[int, pb_anno.Field(1)] = 0
    type: Annotated[int, pb_anno.Field(2)] = 0

    def __bool__(self) -> bool:
        return bool(self.id or self.type)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"id": self.id, "type": self.type}


@dataclasses.dataclass
class FaceEffectItem(pb_msg.BaseMessage):
    effect_id: Annotated[int, pb_anno.Field(1)] = 0
    source: Annotated[int, pb_anno.Field(2)] = 0

    def __bool__(self) -> bool:
        return bool(self.effect_id or self.source)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"effect_id": self.effect_id, "source": self.source}


@dataclasses.dataclass
class FaceEffect(pb_msg.BaseMessage):
    face_effect_type: Annotated[int, pb_anno.Field(1)] = 0
    candidate_face_effects: Annotated[list[FaceEffectItem], pb_anno.Field(2)] = dataclasses.field(default_factory=list)

    def __bool__(self) -> bool:
        return bool(self.face_effect_type or self.candidate_face_effects)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "face_effect_type": self.face_effect_type,
            "candidate_face_effects": [x.to_dict for x in self.candidate_face_effects] if self.candidate_face_effects else None,
        }


@dataclasses.dataclass
class FansLightAnimation(pb_msg.BaseMessage):
    medal_name: Annotated[str, pb_anno.Field(1)] = ""

    def __bool__(self) -> bool:
        return bool(self.medal_name)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"medal_name": self.medal_name}


@dataclasses.dataclass
class EasterEggBenefit(pb_msg.BaseMessage):
    material_url: Annotated[str, pb_anno.Field(1)] = ""
    material_md5: Annotated[str, pb_anno.Field(2)] = ""
    effect_num: Annotated[int, pb_anno.Field(3)] = 0
    effect_num_audience: Annotated[int, pb_anno.Field(4)] = 0
    unlock_text: Annotated[str, pb_anno.Field(5)] = ""
    web_material_url: Annotated[str, pb_anno.Field(6)] = ""
    web_material_md5: Annotated[str, pb_anno.Field(7)] = ""

    def __bool__(self) -> bool:
        return bool(self.material_url or self.material_md5 or self.effect_num or self.effect_num_audience or self.unlock_text or self.web_material_url or self.web_material_md5)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "material_url": self.material_url,
            "material_md5": self.material_md5,
            "effect_num": self.effect_num,
            "effect_num_audience": self.effect_num_audience,
            "unlock_text": self.unlock_text,
            "web_material_url": self.web_material_url,
            "web_material_md5": self.web_material_md5,
        }


@dataclasses.dataclass
class GiftBenefits(pb_msg.BaseMessage):
    easter_egg: Annotated[EasterEggBenefit, pb_anno.Field(1)] = dataclasses.field(default_factory=EasterEggBenefit)
    fans_light_animation: Annotated[FansLightAnimation, pb_anno.Field(2)] = dataclasses.field(default_factory=FansLightAnimation)

    def __bool__(self) -> bool:
        return bool(self.easter_egg or self.fans_light_animation)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "easter_egg": self.easter_egg.to_dict,
            "fans_light_animation": self.fans_light_animation.to_dict,
        }


@dataclasses.dataclass
class GiftItem(pb_msg.BaseMessage):
    gift_id: Annotated[int64, pb_anno.Field(1)] = 0
    gift_name: Annotated[string, pb_anno.Field(2)] = ""
    num: Annotated[int64, pb_anno.Field(3)] = 0
    demarcation: Annotated[int64, pb_anno.Field(4)] = 0
    price: Annotated[int64, pb_anno.Field(5)] = 0
    discount_price: Annotated[int64, pb_anno.Field(6)] = 0
    total_coin: Annotated[int64, pb_anno.Field(7)] = 0
    coin_type: Annotated[string, pb_anno.Field(8)] = ""
    tid: Annotated[string, pb_anno.Field(9)] = ""
    timestamp: Annotated[int64, pb_anno.Field(10)] = 0
    super_batch_gift_num: Annotated[int64, pb_anno.Field(11)] = 0
    batch_combo_id: Annotated[string, pb_anno.Field(12)] = ""
    combo_resources_id: Annotated[int64, pb_anno.Field(13)] = 0
    combo_total_coin: Annotated[int64, pb_anno.Field(14)] = 0
    combo_stay_time: Annotated[int64, pb_anno.Field(15)] = 0
    magnification: Annotated[float, pb_anno.Field(16)] = 0
    show_batch_combo_send: Annotated[bool, pb_anno.Field(17)] = False
    action: Annotated[string, pb_anno.Field(18)] = ""
    effect_block: Annotated[int64, pb_anno.Field(19)] = 0
    is_special_batch: Annotated[int64, pb_anno.Field(20)] = 0
    float_sc_resource_id: Annotated[int64, pb_anno.Field(21)] = 0
    tag_image: Annotated[string, pb_anno.Field(22)] = ""
    crit_prob: Annotated[int64, pb_anno.Field(23)] = 0
    rcost: Annotated[int64, pb_anno.Field(24)] = 0
    test: Annotated[int64, pb_anno.Field(25)] = 0
    face_effect_type: Annotated[int64, pb_anno.Field(26)] = 0
    face_effect_id: Annotated[int64, pb_anno.Field(27)] = 0
    is_naming: Annotated[bool, pb_anno.Field(28)] = False
    receive_user_info: Annotated[ReceiveUserInfo, pb_anno.Field(29)] = dataclasses.field(default_factory=ReceiveUserInfo)
    is_join_receiver: Annotated[bool, pb_anno.Field(30)] = False
    bag_gift: Annotated[BagGiftInfo, pb_anno.Field(31)] = dataclasses.field(default_factory=BagGiftInfo)
    gift_tag: Annotated[list[int64], pb_anno.Field(32)] = dataclasses.field(default_factory=list)
    receiver_uinfo: Annotated[UserInfo, pb_anno.Field(33)] = dataclasses.field(default_factory=UserInfo)
    face_effect_v2: Annotated[FaceEffectV2, pb_anno.Field(34)] = dataclasses.field(default_factory=FaceEffectV2)
    gift_info: Annotated[GiftMaterialSnapShot, pb_anno.Field(35)] = dataclasses.field(default_factory=GiftMaterialSnapShot)
    gift_tip_price: Annotated[int64, pb_anno.Field(36)] = 0
    face_effect: Annotated[FaceEffect, pb_anno.Field(37)] = dataclasses.field(default_factory=FaceEffect)
    benefits: Annotated[GiftBenefits, pb_anno.Field(38)] = dataclasses.field(default_factory=GiftBenefits)
    effect_config: Annotated[EffectConfigItem, pb_anno.Field(39)] = dataclasses.field(default_factory=EffectConfigItem)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "gift_id": self.gift_id,
            "gift_name": self.gift_name,
            "num": self.num,
            "demarcation": self.demarcation,
            "price": self.price,
            "discount_price": self.discount_price,
            "total_coin": self.total_coin,
            "coin_type": self.coin_type,
            "tid": self.tid,
            "timestamp": self.timestamp,
            "super_batch_gift_num": self.super_batch_gift_num,
            "batch_combo_id": self.batch_combo_id,
            "combo_resources_id": self.combo_resources_id,
            "combo_total_coin": self.combo_total_coin,
            "combo_stay_time": self.combo_stay_time,
            "magnification": self.magnification,
            "show_batch_combo_send": self.show_batch_combo_send,
            "action": self.action,
            "effect_block": self.effect_block,
            "is_special_batch": self.is_special_batch,
            "float_sc_resource_id": self.float_sc_resource_id,
            "tag_image": self.tag_image,
            "crit_prob": self.crit_prob,
            "rcost": self.rcost,
            "test": self.test,
            "face_effect_type": self.face_effect_type,
            "face_effect_id": self.face_effect_id,
            "is_naming": self.is_naming,
            "receive_user_info": self.receive_user_info.to_dict,
            "is_join_receiver": self.is_join_receiver,
            "bag_gift": self.bag_gift.to_dict,
            "gift_tag": self.gift_tag,
            "receiver_uinfo": self.receiver_uinfo.to_dict,
            "face_effect_v2": self.face_effect_v2.to_dict,
            "gift_info": self.gift_info.to_dict,
            "gift_tip_price": self.gift_tip_price,
            "face_effect": self.face_effect.to_dict,
            "benefits": self.benefits.to_dict,
            "effect_config": self.effect_config.to_dict,
        }


@dataclasses.dataclass
class BlindGift(pb_msg.BaseMessage):
    blind_gift_config_id: Annotated[int64, pb_anno.Field(1)] = 0
    original_gift_id: Annotated[int64, pb_anno.Field(2)] = 0
    original_gift_name: Annotated[string, pb_anno.Field(3)] = ""
    from_: Annotated[int64, pb_anno.Field(4)] = 0
    gift_action: Annotated[string, pb_anno.Field(5)] = ""
    original_gift_price: Annotated[int64, pb_anno.Field(6)] = 0
    gift_tip_price: Annotated[int64, pb_anno.Field(7)] = 0

    def __bool__(self) -> bool:
        return bool(self.blind_gift_config_id or self.original_gift_id or self.original_gift_name or self.from_ or self.gift_action or self.original_gift_price or self.gift_tip_price)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "blind_gift_config_id": self.blind_gift_config_id,
            "original_gift_id": self.original_gift_id,
            "original_gift_name": self.original_gift_name,
            "from": self.from_,
            "gift_action": self.gift_action,
            "original_gift_price": self.original_gift_price,
            "gift_tip_price": self.gift_tip_price,
        }


@dataclasses.dataclass
class MedalInfo(pb_msg.BaseMessage):
    target_id: Annotated[int64, pb_anno.Field(1)] = 0
    special: Annotated[string, pb_anno.Field(2)] = ""
    anchor_uname: Annotated[string, pb_anno.Field(3)] = ""
    anchor_roomid: Annotated[int64, pb_anno.Field(4)] = 0
    medal_level: Annotated[int64, pb_anno.Field(5)] = 0
    medal_name: Annotated[string, pb_anno.Field(6)] = ""
    medal_color: Annotated[int64, pb_anno.Field(7)] = 0
    medal_color_start: Annotated[int64, pb_anno.Field(8)] = 0
    medal_color_end: Annotated[int64, pb_anno.Field(9)] = 0
    medal_color_border: Annotated[int64, pb_anno.Field(10)] = 0
    is_lighted: Annotated[int64, pb_anno.Field(11)] = 0
    guard_level: Annotated[int64, pb_anno.Field(12)] = 0

    def __bool__(self) -> bool:
        return bool(
            self.target_id
            or self.special
            or self.anchor_uname
            or self.anchor_roomid
            or self.medal_level
            or self.medal_name
            or self.medal_color
            or self.medal_color_start
            or self.medal_color_end
            or self.medal_color_border
            or self.is_lighted
            or self.guard_level
        )

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "target_id": self.target_id,
            "special": self.special,
            "anchor_uname": self.anchor_uname,
            "anchor_roomid": self.anchor_roomid,
            "medal_level": self.medal_level,
            "medal_name": self.medal_name,
            "medal_color": self.medal_color,
            "medal_color_start": self.medal_color_start,
            "medal_color_end": self.medal_color_end,
            "medal_color_border": self.medal_color_border,
            "is_lighted": self.is_lighted,
            "guard_level": self.guard_level,
        }


@dataclasses.dataclass
class SendMaster(pb_msg.BaseMessage):
    uname: Annotated[str, pb_anno.Field(1)] = ""
    uid: Annotated[int, pb_anno.Field(2)] = 0

    def __bool__(self) -> bool:
        return bool(self.uname or self.uid)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {"uid": self.uid, "uname": self.uname}


@dataclasses.dataclass
class SEND_GIFT_V2(pb_msg.BaseMessage):
    uid: Annotated[int64, pb_anno.Field(1)] = 0
    uname: Annotated[string, pb_anno.Field(2)] = ""
    face: Annotated[string, pb_anno.Field(3)] = ""
    name_color: Annotated[string, pb_anno.Field(4)] = ""
    guard_level: Annotated[int64, pb_anno.Field(5)] = 0
    svga_block: Annotated[int64, pb_anno.Field(6)] = 0
    send_master: Annotated[SendMaster, pb_anno.Field(7)] = dataclasses.field(default_factory=SendMaster)
    medal_info: Annotated[MedalInfo, pb_anno.Field(8)] = dataclasses.field(default_factory=MedalInfo)
    blind_gift: Annotated[BlindGift, pb_anno.Field(9)] = dataclasses.field(default_factory=BlindGift)
    gift_list: Annotated[list[GiftItem], pb_anno.Field(10)] = dataclasses.field(default_factory=list)
    switch: Annotated[bool, pb_anno.Field(11)] = False
    test: Annotated[int, pb_anno.Field(12)] = 0
    wealth_info: Annotated[WealthInfo, pb_anno.Field(13)] = dataclasses.field(default_factory=WealthInfo)
    group_medal: Annotated[GroupMedalBrief, pb_anno.Field(14)] = dataclasses.field(default_factory=GroupMedalBrief)
    sender_uinfo: Annotated[UserInfo, pb_anno.Field(15)] = dataclasses.field(default_factory=UserInfo)

    @property
    def to_dict(self) -> dict | None:
        if not self:
            return None
        return {
            "uid": self.uid,
            "uname": self.uname,
            "face": self.face,
            "name_color": self.name_color,
            "guard_level": self.guard_level,
            "svga_block": self.svga_block,
            "send_master": self.send_master.to_dict,
            "medal_info": self.medal_info.to_dict,
            "blind_gift": self.blind_gift.to_dict,
            "gift_list": [x.to_dict for x in self.gift_list],
            "switch": self.switch,
            "test": self.test,
            "wealth_info": self.wealth_info.to_dict,
            "group_medal": self.group_medal.to_dict,
            "sender_uinfo": self.sender_uinfo.to_dict,
        }
