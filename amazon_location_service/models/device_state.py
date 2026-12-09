from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cell_signals import CellSignals, CellSignalsDict
from .positional_accuracy import PositionalAccuracy, PositionalAccuracyDict
from .wi_fi_access_point import WiFiAccessPoint, WiFiAccessPointDict


class DeviceState(SdkBaseModel):
    device_id: str = Field(alias="DeviceId")
    """The device identifier."""

    sample_time: RFC3339DateTime = Field(alias="SampleTime")
    """The timestamp at which the device's position was determined. Uses ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    position: list[float] = Field(alias="Position")
    """The last known device position."""

    accuracy: Optional[PositionalAccuracy] = Field(default=UNSET, alias="Accuracy")
    ipv4_address: Optional[str] = Field(default=UNSET, alias="Ipv4Address")
    """The device's Ipv4 address."""

    wi_fi_access_points: Optional[list[WiFiAccessPoint]] = Field(default=UNSET, alias="WiFiAccessPoints")
    """The Wi-Fi access points the device is using."""

    cell_signals: Optional[CellSignals] = Field(default=UNSET, alias="CellSignals")


class DeviceStateDict(TypedDict):
    device_id: str
    sample_time: RFC3339DateTime
    position: list[float]
    accuracy: NotRequired[PositionalAccuracyDict]
    ipv4_address: NotRequired[str]
    wi_fi_access_points: NotRequired[list[WiFiAccessPointDict]]
    cell_signals: NotRequired[CellSignalsDict]
