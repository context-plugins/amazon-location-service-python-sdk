from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.accessibility_attribute import AccessibilityAttributeOrStr
from .route_intermodal_pedestrian_options import RouteIntermodalPedestrianOptions, RouteIntermodalPedestrianOptionsDict
from .route_intermodal_rental_options import RouteIntermodalRentalOptions, RouteIntermodalRentalOptionsDict
from .route_intermodal_taxi_options import RouteIntermodalTaxiOptions, RouteIntermodalTaxiOptionsDict
from .route_intermodal_transit_options import RouteIntermodalTransitOptions, RouteIntermodalTransitOptionsDict
from .route_intermodal_vehicle_options import RouteIntermodalVehicleOptions, RouteIntermodalVehicleOptionsDict


class RouteIntermodalOptions(SdkBaseModel):
    accessibility_attributes: Optional[list[AccessibilityAttributeOrStr]] = Field(
        default=UNSET, alias="AccessibilityAttributes"
    )
    """Accessibility attributes to consider when calculating the route."""

    max_transfers: Optional[int] = Field(default=UNSET, alias="MaxTransfers")
    """Maximum number of transfers allowed when calculating the route."""

    pedestrian: Optional[RouteIntermodalPedestrianOptions] = Field(default=UNSET, alias="Pedestrian")
    rental: Optional[RouteIntermodalRentalOptions] = Field(default=UNSET, alias="Rental")
    taxi: Optional[RouteIntermodalTaxiOptions] = Field(default=UNSET, alias="Taxi")
    transit: Optional[RouteIntermodalTransitOptions] = Field(default=UNSET, alias="Transit")
    vehicle: Optional[RouteIntermodalVehicleOptions] = Field(default=UNSET, alias="Vehicle")


class RouteIntermodalOptionsDict(TypedDict):
    accessibility_attributes: NotRequired[list[AccessibilityAttributeOrStr]]
    max_transfers: NotRequired[int]
    pedestrian: NotRequired[RouteIntermodalPedestrianOptionsDict]
    rental: NotRequired[RouteIntermodalRentalOptionsDict]
    taxi: NotRequired[RouteIntermodalTaxiOptionsDict]
    transit: NotRequired[RouteIntermodalTransitOptionsDict]
    vehicle: NotRequired[RouteIntermodalVehicleOptionsDict]
