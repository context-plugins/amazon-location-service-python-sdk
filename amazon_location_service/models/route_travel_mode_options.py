from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_car_options import RouteCarOptions, RouteCarOptionsDict
from .route_intermodal_options import RouteIntermodalOptions, RouteIntermodalOptionsDict
from .route_pedestrian_options import RoutePedestrianOptions, RoutePedestrianOptionsDict
from .route_scooter_options import RouteScooterOptions, RouteScooterOptionsDict
from .route_transit_options import RouteTransitOptions, RouteTransitOptionsDict
from .route_truck_options import RouteTruckOptions, RouteTruckOptionsDict


class RouteTravelModeOptions(SdkBaseModel):
    car: Optional[RouteCarOptions] = Field(default=UNSET, alias="Car")
    pedestrian: Optional[RoutePedestrianOptions] = Field(default=UNSET, alias="Pedestrian")
    scooter: Optional[RouteScooterOptions] = Field(default=UNSET, alias="Scooter")
    truck: Optional[RouteTruckOptions] = Field(default=UNSET, alias="Truck")
    intermodal: Optional[RouteIntermodalOptions] = Field(default=UNSET, alias="Intermodal")
    transit: Optional[RouteTransitOptions] = Field(default=UNSET, alias="Transit")


class RouteTravelModeOptionsDict(TypedDict):
    car: NotRequired[RouteCarOptionsDict]
    pedestrian: NotRequired[RoutePedestrianOptionsDict]
    scooter: NotRequired[RouteScooterOptionsDict]
    truck: NotRequired[RouteTruckOptionsDict]
    intermodal: NotRequired[RouteIntermodalOptionsDict]
    transit: NotRequired[RouteTransitOptionsDict]
