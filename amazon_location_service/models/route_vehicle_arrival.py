from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_vehicle_place import RouteVehiclePlace, RouteVehiclePlaceDict


class RouteVehicleArrival(SdkBaseModel):
    place: RouteVehiclePlace = Field(alias="Place")
    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The arrival time."""


class RouteVehicleArrivalDict(TypedDict):
    place: RouteVehiclePlaceDict
    time: NotRequired[str]
