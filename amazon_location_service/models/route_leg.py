from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.travel_mode_amazon_location_service_routes_api import TravelModeAmazonLocationServiceRoutesApiOrStr
from .enums.type_route_leg import TypeRouteLegOrStr
from .route_ferry_leg_details import RouteFerryLegDetails, RouteFerryLegDetailsDict
from .route_leg_geometry import RouteLegGeometry, RouteLegGeometryDict
from .route_pedestrian_leg_details import RoutePedestrianLegDetails, RoutePedestrianLegDetailsDict
from .route_rental_leg_details import RouteRentalLegDetails, RouteRentalLegDetailsDict
from .route_taxi_leg_details import RouteTaxiLegDetails, RouteTaxiLegDetailsDict
from .route_transit_leg_details import RouteTransitLegDetails, RouteTransitLegDetailsDict
from .route_vehicle_leg_details import RouteVehicleLegDetails, RouteVehicleLegDetailsDict


class RouteLeg(SdkBaseModel):
    ferry_leg_details: Optional[RouteFerryLegDetails] = Field(default=UNSET, alias="FerryLegDetails")
    geometry: RouteLegGeometry = Field(alias="Geometry")
    language: Optional[str] = Field(default=UNSET, alias="Language")
    """List of languages for instructions within steps in the response. Not supported in ap-southeast-1 and
    ap-southeast-5 regions for GrabMaps customers."""

    pedestrian_leg_details: Optional[RoutePedestrianLegDetails] = Field(default=UNSET, alias="PedestrianLegDetails")
    travel_mode: TravelModeAmazonLocationServiceRoutesApiOrStr = Field(alias="TravelMode")
    """Specifies the mode of transport when calculating a route. Used in estimating the speed of travel and road
    compatibility. Default value: Car"""

    type_: TypeRouteLegOrStr = Field(alias="Type")
    """Type of the leg."""

    vehicle_leg_details: Optional[RouteVehicleLegDetails] = Field(default=UNSET, alias="VehicleLegDetails")
    rental_leg_details: Optional[RouteRentalLegDetails] = Field(default=UNSET, alias="RentalLegDetails")
    taxi_leg_details: Optional[RouteTaxiLegDetails] = Field(default=UNSET, alias="TaxiLegDetails")
    transit_leg_details: Optional[RouteTransitLegDetails] = Field(default=UNSET, alias="TransitLegDetails")


class RouteLegDict(TypedDict):
    ferry_leg_details: NotRequired[RouteFerryLegDetailsDict]
    geometry: RouteLegGeometryDict
    language: NotRequired[str]
    pedestrian_leg_details: NotRequired[RoutePedestrianLegDetailsDict]
    travel_mode: TravelModeAmazonLocationServiceRoutesApiOrStr
    type_: TypeRouteLegOrStr
    vehicle_leg_details: NotRequired[RouteVehicleLegDetailsDict]
    rental_leg_details: NotRequired[RouteRentalLegDetailsDict]
    taxi_leg_details: NotRequired[RouteTaxiLegDetailsDict]
    transit_leg_details: NotRequired[RouteTransitLegDetailsDict]
