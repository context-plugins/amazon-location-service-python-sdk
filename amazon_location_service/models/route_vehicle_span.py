from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.car_access import CarAccessOrStr
from .enums.gate import GateOrStr
from .enums.railway_crossing import RailwayCrossingOrStr
from .enums.road_attribute import RoadAttributeOrStr
from .enums.scooter_access import ScooterAccessOrStr
from .enums.truck_access import TruckAccessOrStr
from .localized_string import LocalizedString, LocalizedStringDict
from .route_number import RouteNumber, RouteNumberDict
from .route_span_dynamic_speed_details import RouteSpanDynamicSpeedDetails, RouteSpanDynamicSpeedDetailsDict
from .route_span_speed_limit_details import RouteSpanSpeedLimitDetails, RouteSpanSpeedLimitDetailsDict


class RouteVehicleSpan(SdkBaseModel):
    best_case_duration: Optional[int] = Field(default=UNSET, alias="BestCaseDuration")
    """Duration of the computed span without traffic congestion. Unit: seconds"""

    car_access: Optional[list[CarAccessOrStr]] = Field(default=UNSET, alias="CarAccess")
    """Access attributes for a car corresponding to the span."""

    country: Optional[str] = Field(default=UNSET, alias="Country")
    """3 letter Country code corresponding to the Span."""

    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """Distance of the computed span. This feature doesn't split a span, but is always computed on a span split by other
    properties."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """Duration of the computed span. This feature doesn't split a span, but is always computed on a span split by other
    properties. Unit: seconds"""

    dynamic_speed: Optional[RouteSpanDynamicSpeedDetails] = Field(default=UNSET, alias="DynamicSpeed")
    functional_classification: Optional[int] = Field(default=UNSET, alias="FunctionalClassification")
    """A numerical value indicating the functional classification of the road segment corresponding to the span.
    Classification values are part of the hierarchical network that helps determine a logical and efficient route, and
    have the following definitions: Roads that allow for high volume, maximum speed traffic movement between and through
    major metropolitan areas. Roads that are used to channel traffic to functional class 1 roads for travel between and
    through cities in the shortest amount of time. Roads that intersect functional class 2 roads and provide a high
    volume of traffic movement at a lo"""

    gate: Optional[GateOrStr] = Field(default=UNSET, alias="Gate")
    """Attributes corresponding to a gate. The gate is present at the end of the returned span."""

    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Offset in the leg geometry corresponding to the start of this span."""

    incidents: Optional[list[int]] = Field(default=UNSET, alias="Incidents")
    """Incidents corresponding to the span. These index into the Incidents in the parent Leg."""

    names: Optional[list[LocalizedString]] = Field(default=UNSET, alias="Names")
    """Provides an array of names of the vehicle span in available languages."""

    notices: Optional[list[int]] = Field(default=UNSET, alias="Notices")
    """Notices are additional information returned that indicate issues that occurred during route calculation."""

    railway_crossing: Optional[RailwayCrossingOrStr] = Field(default=UNSET, alias="RailwayCrossing")
    """Attributes corresponding to a railway crossing. The gate is present at the end of the returned span."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """2-3 letter Region code corresponding to the Span. This is either a province or a state."""

    road_attributes: Optional[list[RoadAttributeOrStr]] = Field(default=UNSET, alias="RoadAttributes")
    """Attributes for the road segment corresponding to the span."""

    route_numbers: Optional[list[RouteNumber]] = Field(default=UNSET, alias="RouteNumbers")
    """Designated route name or number corresponding to the span."""

    scooter_access: Optional[list[ScooterAccessOrStr]] = Field(default=UNSET, alias="ScooterAccess")
    """Access attributes for a scooter corresponding to the span."""

    speed_limit: Optional[RouteSpanSpeedLimitDetails] = Field(default=UNSET, alias="SpeedLimit")
    toll_systems: Optional[list[int]] = Field(default=UNSET, alias="TollSystems")
    """Toll systems are authorities that collect payments for the toll."""

    truck_access: Optional[list[TruckAccessOrStr]] = Field(default=UNSET, alias="TruckAccess")
    """Access attributes for a truck corresponding to the span."""

    truck_road_types: Optional[list[int]] = Field(default=UNSET, alias="TruckRoadTypes")
    """Truck road type identifiers. BK1 through BK4 apply only to Sweden. A2,A4,B2,B4,C,D,ET2,ET4 apply only to Mexico.
    There are currently no other supported values as of 26th April 2024."""

    typical_duration: Optional[int] = Field(default=UNSET, alias="TypicalDuration")
    """Duration of the computed span under typical traffic congestion. Unit: seconds"""

    zones: Optional[list[int]] = Field(default=UNSET, alias="Zones")
    """Zones corresponding to this leg of the route."""


class RouteVehicleSpanDict(TypedDict):
    best_case_duration: NotRequired[int]
    car_access: NotRequired[list[CarAccessOrStr]]
    country: NotRequired[str]
    distance: NotRequired[int]
    duration: NotRequired[int]
    dynamic_speed: NotRequired[RouteSpanDynamicSpeedDetailsDict]
    functional_classification: NotRequired[int]
    gate: NotRequired[GateOrStr]
    geometry_offset: NotRequired[int]
    incidents: NotRequired[list[int]]
    names: NotRequired[list[LocalizedStringDict]]
    notices: NotRequired[list[int]]
    railway_crossing: NotRequired[RailwayCrossingOrStr]
    region: NotRequired[str]
    road_attributes: NotRequired[list[RoadAttributeOrStr]]
    route_numbers: NotRequired[list[RouteNumberDict]]
    scooter_access: NotRequired[list[ScooterAccessOrStr]]
    speed_limit: NotRequired[RouteSpanSpeedLimitDetailsDict]
    toll_systems: NotRequired[list[int]]
    truck_access: NotRequired[list[TruckAccessOrStr]]
    truck_road_types: NotRequired[list[int]]
    typical_duration: NotRequired[int]
    zones: NotRequired[list[int]]
