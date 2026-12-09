from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .positional_accuracy import PositionalAccuracy, PositionalAccuracyDict


class ListDevicePositionsResponseEntry(SdkBaseModel):
    device_id: str = Field(alias="DeviceId")
    """The ID of the device for this position."""

    sample_time: RFC3339DateTime = Field(alias="SampleTime")
    """The timestamp at which the device position was determined. Uses ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    position: list[float] = Field(alias="Position")
    """The last known device position. Empty if no positions currently stored."""

    accuracy: Optional[PositionalAccuracy] = Field(default=UNSET, alias="Accuracy")
    position_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="PositionProperties")
    """The properties associated with the position."""


class ListDevicePositionsResponseEntryDict(TypedDict):
    device_id: str
    sample_time: RFC3339DateTime
    position: list[float]
    accuracy: NotRequired[PositionalAccuracyDict]
    position_properties: NotRequired[dict[str, str]]
