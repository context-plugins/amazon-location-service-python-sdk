from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_position import DevicePosition, DevicePositionDict


class GetDevicePositionHistoryResponse(SdkBaseModel):
    device_positions: list[DevicePosition] = Field(alias="DevicePositions")
    """Contains the position history details for the requested device."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token indicating there are additional pages available. You can use the token in a following request
    to fetch the next set of results."""


class GetDevicePositionHistoryResponseDict(TypedDict):
    device_positions: list[DevicePositionDict]
    next_token: NotRequired[str]
