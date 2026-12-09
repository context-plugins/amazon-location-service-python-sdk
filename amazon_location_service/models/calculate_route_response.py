from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .calculate_route_summary import CalculateRouteSummary, CalculateRouteSummaryDict
from .leg import Leg, LegDict


class CalculateRouteResponse(SdkBaseModel):
    legs: list[Leg] = Field(alias="Legs")
    """Contains details about each path between a pair of positions included along a route such as: StartPosition,
    EndPosition, Distance, DurationSeconds, Geometry, and Steps. The number of legs returned corresponds to one fewer
    than the total number of positions in the request. For example, a route with a departure position and destination
    position returns one leg with the positions snapped to a nearby road: The StartPosition is the departure position.
    The EndPosition is the destination position. A route with a waypoint between the departure and destination position
    returns two legs with the positio"""

    summary: CalculateRouteSummary = Field(alias="Summary")


class CalculateRouteResponseDict(TypedDict):
    legs: list[LegDict]
    summary: CalculateRouteSummaryDict
