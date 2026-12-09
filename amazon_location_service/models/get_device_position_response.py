from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .positional_accuracy import PositionalAccuracy, PositionalAccuracyDict


class GetDevicePositionResponse(SdkBaseModel):
    device_id: Optional[str] = Field(default=UNSET, alias="DeviceId")
    """The device whose position you retrieved."""

    sample_time: RFC3339DateTime = Field(alias="SampleTime")
    """The timestamp at which the device's position was determined. Uses ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    received_time: RFC3339DateTime = Field(alias="ReceivedTime")
    """The timestamp for when the tracker resource received the device position. Uses ISO 8601 format:
    YYYY-MM-DDThh:mm:ss.sssZ."""

    position: list[float] = Field(alias="Position")
    """The last known device position."""

    accuracy: Optional[PositionalAccuracy] = Field(default=UNSET, alias="Accuracy")
    position_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="PositionProperties")
    """The properties associated with the position."""


class GetDevicePositionResponseDict(TypedDict):
    device_id: NotRequired[str]
    sample_time: RFC3339DateTime
    received_time: RFC3339DateTime
    position: list[float]
    accuracy: NotRequired[PositionalAccuracyDict]
    position_properties: NotRequired[dict[str, str]]
