from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_matrix_car_options import RouteMatrixCarOptions, RouteMatrixCarOptionsDict
from .route_matrix_scooter_options import RouteMatrixScooterOptions, RouteMatrixScooterOptionsDict
from .route_matrix_truck_options import RouteMatrixTruckOptions, RouteMatrixTruckOptionsDict


class RouteMatrixTravelModeOptions(SdkBaseModel):
    car: Optional[RouteMatrixCarOptions] = Field(default=UNSET, alias="Car")
    scooter: Optional[RouteMatrixScooterOptions] = Field(default=UNSET, alias="Scooter")
    truck: Optional[RouteMatrixTruckOptions] = Field(default=UNSET, alias="Truck")


class RouteMatrixTravelModeOptionsDict(TypedDict):
    car: NotRequired[RouteMatrixCarOptionsDict]
    scooter: NotRequired[RouteMatrixScooterOptionsDict]
    truck: NotRequired[RouteMatrixTruckOptionsDict]
