from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeZone(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the time zone, following the IANA time zone standard. For example, America/Los_Angeles."""

    offset: Optional[int] = Field(default=UNSET, alias="Offset")
    """The time zone's offset, in seconds, from UTC."""


class TimeZoneDict(TypedDict):
    name: str
    offset: NotRequired[int]
