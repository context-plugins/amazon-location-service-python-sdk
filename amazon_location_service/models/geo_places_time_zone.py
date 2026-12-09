from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GeoPlacesTimeZone(SdkBaseModel):
    name: str = Field(alias="Name")
    """The time zone name."""

    offset: Optional[str] = Field(default=UNSET, alias="Offset")
    """Time zone offset of the timezone from UTC."""

    offset_seconds: Optional[int] = Field(default=UNSET, alias="OffsetSeconds")
    """The offset of the time zone from UTC, in seconds."""


class GeoPlacesTimeZoneDict(TypedDict):
    name: str
    offset: NotRequired[str]
    offset_seconds: NotRequired[int]
