from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.engine import EngineOrStr
from .enums.mode_route_taxi_transport_mode_details import ModeRouteTaxiTransportModeDetailsOrStr


class RouteTaxiTransportModeDetails(SdkBaseModel):
    available_seats: Optional[int] = Field(default=UNSET, alias="AvailableSeats")
    """Number of available seats in the vehicle."""

    category: Optional[str] = Field(default=UNSET, alias="Category")
    """Human readable transport category."""

    color: Optional[str] = Field(default=UNSET, alias="Color")
    """Color of the transport polyline and background for the transport name."""

    engine: Optional[EngineOrStr] = Field(default=UNSET, alias="Engine")
    """Vehicle engine type."""

    license_plate: Optional[str] = Field(default=UNSET, alias="LicensePlate")
    """Vehicle license plate number."""

    mode: ModeRouteTaxiTransportModeDetailsOrStr = Field(alias="Mode")
    """Mode of the taxi transport."""

    model: Optional[str] = Field(default=UNSET, alias="Model")
    """Vehicle model."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Vehicle name or mobility provider name."""

    text_color: Optional[str] = Field(default=UNSET, alias="TextColor")
    """Color of the transport name text."""


class RouteTaxiTransportModeDetailsDict(TypedDict):
    available_seats: NotRequired[int]
    category: NotRequired[str]
    color: NotRequired[str]
    engine: NotRequired[EngineOrStr]
    license_plate: NotRequired[str]
    mode: ModeRouteTaxiTransportModeDetailsOrStr
    model: NotRequired[str]
    name: NotRequired[str]
    text_color: NotRequired[str]
