from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .road_snap_truck_options import RoadSnapTruckOptions, RoadSnapTruckOptionsDict


class RoadSnapTravelModeOptions(SdkBaseModel):
    truck: Optional[RoadSnapTruckOptions] = Field(default=UNSET, alias="Truck")


class RoadSnapTravelModeOptionsDict(TypedDict):
    truck: NotRequired[RoadSnapTruckOptionsDict]
