from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StrategyRouteMatrixMatchingOptions(str, Enum):
    """Strategy that defines matching of the position onto the road network. MatchAny considers all roads possible,
    whereas MatchMostSignificantRoad matches to the most significant road."""

    MATCH_ANY = "MatchAny"
    MATCH_MOST_SIGNIFICANT_ROAD = "MatchMostSignificantRoad"

    __str__ = str.__str__


StrategyRouteMatrixMatchingOptionsOrStr: TypeAlias = Annotated[
    StrategyRouteMatrixMatchingOptions | str, open_enum_validator(StrategyRouteMatrixMatchingOptions)
]
