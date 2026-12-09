from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_pedestrian_place import RoutePedestrianPlace, RoutePedestrianPlaceDict


class RoutePedestrianDeparture(SdkBaseModel):
    place: RoutePedestrianPlace = Field(alias="Place")
    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The departure time."""


class RoutePedestrianDepartureDict(TypedDict):
    place: RoutePedestrianPlaceDict
    time: NotRequired[str]
