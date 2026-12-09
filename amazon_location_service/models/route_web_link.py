from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.device_type import DeviceTypeOrStr


class RouteWebLink(SdkBaseModel):
    anchor_text: Optional[str] = Field(default=UNSET, alias="AnchorText")
    """The interactive or clickable portion of the text."""

    description: str = Field(alias="Description")
    """Text describing the URL."""

    device_type: Optional[DeviceTypeOrStr] = Field(default=UNSET, alias="DeviceType")
    """Device type for which the link is intended."""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The URL of the link."""


class RouteWebLinkDict(TypedDict):
    anchor_text: NotRequired[str]
    description: str
    device_type: NotRequired[DeviceTypeOrStr]
    url: NotRequired[str]
