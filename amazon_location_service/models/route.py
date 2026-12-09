from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_leg import RouteLeg, RouteLegDict
from .route_major_road_label import RouteMajorRoadLabel, RouteMajorRoadLabelDict
from .route_summary import RouteSummary, RouteSummaryDict


class Route(SdkBaseModel):
    legs: list[RouteLeg] = Field(alias="Legs")
    """A leg is a section of a route from one waypoint to the next. A leg could be of type Vehicle, Pedestrian or Ferry.
    Legs of different types could occur together within a single route. For example, a car employing the use of a Ferry
    will contain Vehicle legs corresponding to journey on land, and Ferry legs corresponding to the journey via
    Ferry."""

    major_road_labels: list[RouteMajorRoadLabel] = Field(alias="MajorRoadLabels")
    """Important labels including names and route numbers that differentiate the current route from the alternatives
    presented."""

    summary: Optional[RouteSummary] = Field(default=UNSET, alias="Summary")


class RouteDict(TypedDict):
    legs: list[RouteLegDict]
    major_road_labels: list[RouteMajorRoadLabelDict]
    summary: NotRequired[RouteSummaryDict]
