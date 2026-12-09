from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class AccessPoint(SdkBaseModel):
    position: Optional[list[float]] = Field(default=UNSET, alias="Position")
    """The position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The type of access point, indicating its intended use. Only applies to results of type place."""

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Set to true for the primary access position when the place has more than one access point."""

    label: Optional[str] = Field(default=UNSET, alias="Label")
    """A short textual description of the access point, such as "North Entrance"."""


class AccessPointDict(TypedDict):
    position: NotRequired[list[float]]
    type_: NotRequired[TypeOrStr]
    primary: NotRequired[bool]
    label: NotRequired[str]
