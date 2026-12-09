from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .positional_accuracy import PositionalAccuracy, PositionalAccuracyDict


class DevicePositionUpdate(SdkBaseModel):
    device_id: str = Field(alias="DeviceId")
    """The device associated to the position update."""

    sample_time: RFC3339DateTime = Field(alias="SampleTime")
    """The timestamp at which the device's position was determined. Uses ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""

    position: list[float] = Field(alias="Position")
    """The latest device position defined in WGS 84 format: [X or longitude, Y or latitude]."""

    accuracy: Optional[PositionalAccuracy] = Field(default=UNSET, alias="Accuracy")
    position_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="PositionProperties")
    """Associates one of more properties with the position update. A property is a key-value pair stored with the
    position update and added to any geofence event the update may trigger. Format: "key" : "value"
    """


class DevicePositionUpdateDict(TypedDict):
    device_id: str
    sample_time: RFC3339DateTime
    position: list[float]
    accuracy: NotRequired[PositionalAccuracyDict]
    position_properties: NotRequired[dict[str, str]]
