from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_pedestrian_place import RoutePedestrianPlace, RoutePedestrianPlaceDict


class RoutePedestrianArrival(SdkBaseModel):
    place: RoutePedestrianPlace = Field(alias="Place")
    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The arrival time."""


class RoutePedestrianArrivalDict(TypedDict):
    place: RoutePedestrianPlaceDict
    time: NotRequired[str]
