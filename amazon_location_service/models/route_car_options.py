from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.engine_type_amazon_location_service_routes_api import EngineTypeAmazonLocationServiceRoutesApiOrStr
from .route_vehicle_license_plate import RouteVehicleLicensePlate, RouteVehicleLicensePlateDict


class RouteCarOptions(SdkBaseModel):
    engine_type: Optional[EngineTypeAmazonLocationServiceRoutesApiOrStr] = Field(default=UNSET, alias="EngineType")
    """Engine type of the vehicle. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    license_plate: Optional[RouteVehicleLicensePlate] = Field(default=UNSET, alias="LicensePlate")
    max_speed: Optional[float] = Field(default=UNSET, alias="MaxSpeed")
    """Maximum speed specified. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. Unit:
    kilometers per hour"""

    occupancy: Optional[int] = Field(default=UNSET, alias="Occupancy")
    """The number of occupants in the vehicle. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
    customers. Default value: 1"""


class RouteCarOptionsDict(TypedDict):
    engine_type: NotRequired[EngineTypeAmazonLocationServiceRoutesApiOrStr]
    license_plate: NotRequired[RouteVehicleLicensePlateDict]
    max_speed: NotRequired[float]
    occupancy: NotRequired[int]
