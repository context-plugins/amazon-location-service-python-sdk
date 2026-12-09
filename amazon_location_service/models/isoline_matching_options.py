from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.strategy import StrategyOrStr


class IsolineMatchingOptions(SdkBaseModel):
    name_hint: Optional[str] = Field(default=UNSET, alias="NameHint")
    """The expected street name near the point. Helps disambiguate matching when multiple roads are within range."""

    on_road_threshold: Optional[int] = Field(default=UNSET, alias="OnRoadThreshold")
    """The maximum distance in meters that a point can be from a road while still being considered "on" that road.
    Points further than this distance require explicit matching. Unit: meters"""

    radius: Optional[int] = Field(default=UNSET, alias="Radius")
    """The maximum distance in meters to search for roads to match to. Points with no roads within this radius will fail
    to match. The roads that are considered within this radius are determined by the specified Strategy Unit: meters"""

    strategy: Optional[StrategyOrStr] = Field(default=UNSET, alias="Strategy")
    """Determines how points are matched to the road network. MatchAny finds the nearest viable road segment, while
    MatchMostSignificantRoad prioritizes major roads."""


class IsolineMatchingOptionsDict(TypedDict):
    name_hint: NotRequired[str]
    on_road_threshold: NotRequired[int]
    radius: NotRequired[int]
    strategy: NotRequired[StrategyOrStr]
