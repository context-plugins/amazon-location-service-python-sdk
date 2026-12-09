from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_matrix_vehicle_license_plate import RouteMatrixVehicleLicensePlate, RouteMatrixVehicleLicensePlateDict


class RouteMatrixScooterOptions(SdkBaseModel):
    license_plate: Optional[RouteMatrixVehicleLicensePlate] = Field(default=UNSET, alias="LicensePlate")
    max_speed: Optional[float] = Field(default=UNSET, alias="MaxSpeed")
    """Maximum speed. Unit: kilometers per hour"""

    occupancy: Optional[int] = Field(default=UNSET, alias="Occupancy")
    """The number of occupants in the vehicle. Default value: 1"""


class RouteMatrixScooterOptionsDict(TypedDict):
    license_plate: NotRequired[RouteMatrixVehicleLicensePlateDict]
    max_speed: NotRequired[float]
    occupancy: NotRequired[int]
