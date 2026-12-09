from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.strategy_route_matrix_matching_options import StrategyRouteMatrixMatchingOptionsOrStr


class RouteMatrixMatchingOptions(SdkBaseModel):
    name_hint: Optional[str] = Field(default=UNSET, alias="NameHint")
    """Attempts to match the provided position to a road similar to the provided name."""

    on_road_threshold: Optional[int] = Field(default=UNSET, alias="OnRoadThreshold")
    """If the distance to a highway/bridge/tunnel/sliproad is within threshold, the waypoint will be snapped to the
    highway/bridge/tunnel/sliproad. Unit: meters"""

    radius: Optional[int] = Field(default=UNSET, alias="Radius")
    """Considers all roads within the provided radius to match the provided destination to. The roads that are
    considered are determined by the provided Strategy. Unit: meters"""

    strategy: Optional[StrategyRouteMatrixMatchingOptionsOrStr] = Field(default=UNSET, alias="Strategy")
    """Strategy that defines matching of the position onto the road network. MatchAny considers all roads possible,
    whereas MatchMostSignificantRoad matches to the most significant road."""


class RouteMatrixMatchingOptionsDict(TypedDict):
    name_hint: NotRequired[str]
    on_road_threshold: NotRequired[int]
    radius: NotRequired[int]
    strategy: NotRequired[StrategyRouteMatrixMatchingOptionsOrStr]
