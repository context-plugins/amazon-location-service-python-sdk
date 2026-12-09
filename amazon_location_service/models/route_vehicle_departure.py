from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_vehicle_place import RouteVehiclePlace, RouteVehiclePlaceDict


class RouteVehicleDeparture(SdkBaseModel):
    place: RouteVehiclePlace = Field(alias="Place")
    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The departure time."""


class RouteVehicleDepartureDict(TypedDict):
    place: RouteVehiclePlaceDict
    time: NotRequired[str]
