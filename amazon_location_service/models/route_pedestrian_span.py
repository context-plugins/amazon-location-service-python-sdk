from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.pedestrian_access import PedestrianAccessOrStr
from .enums.road_attribute import RoadAttributeOrStr
from .localized_string import LocalizedString, LocalizedStringDict
from .route_number import RouteNumber, RouteNumberDict
from .route_span_dynamic_speed_details import RouteSpanDynamicSpeedDetails, RouteSpanDynamicSpeedDetailsDict
from .route_span_speed_limit_details import RouteSpanSpeedLimitDetails, RouteSpanSpeedLimitDetailsDict


class RoutePedestrianSpan(SdkBaseModel):
    best_case_duration: Optional[int] = Field(default=UNSET, alias="BestCaseDuration")
    """Duration of the computed span without traffic congestion. Unit: seconds"""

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

    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Offset in the leg geometry corresponding to the start of this span."""

    incidents: Optional[list[int]] = Field(default=UNSET, alias="Incidents")
    """Incidents corresponding to the span. These index into the Incidents in the parent Leg."""

    names: Optional[list[LocalizedString]] = Field(default=UNSET, alias="Names")
    """Provides an array of names of the pedestrian span in available languages."""

    pedestrian_access: Optional[list[PedestrianAccessOrStr]] = Field(default=UNSET, alias="PedestrianAccess")
    """Access attributes for a pedestrian corresponding to the span."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """2-3 letter Region code corresponding to the Span. This is either a province or a state."""

    road_attributes: Optional[list[RoadAttributeOrStr]] = Field(default=UNSET, alias="RoadAttributes")
    """Attributes for the road segment corresponding to the span."""

    route_numbers: Optional[list[RouteNumber]] = Field(default=UNSET, alias="RouteNumbers")
    """Designated route name or number corresponding to the span."""

    speed_limit: Optional[RouteSpanSpeedLimitDetails] = Field(default=UNSET, alias="SpeedLimit")
    typical_duration: Optional[int] = Field(default=UNSET, alias="TypicalDuration")
    """Duration of the computed span under typical traffic congestion. Unit: seconds"""


class RoutePedestrianSpanDict(TypedDict):
    best_case_duration: NotRequired[int]
    country: NotRequired[str]
    distance: NotRequired[int]
    duration: NotRequired[int]
    dynamic_speed: NotRequired[RouteSpanDynamicSpeedDetailsDict]
    functional_classification: NotRequired[int]
    geometry_offset: NotRequired[int]
    incidents: NotRequired[list[int]]
    names: NotRequired[list[LocalizedStringDict]]
    pedestrian_access: NotRequired[list[PedestrianAccessOrStr]]
    region: NotRequired[str]
    road_attributes: NotRequired[list[RoadAttributeOrStr]]
    route_numbers: NotRequired[list[RouteNumberDict]]
    speed_limit: NotRequired[RouteSpanSpeedLimitDetailsDict]
    typical_duration: NotRequired[int]
