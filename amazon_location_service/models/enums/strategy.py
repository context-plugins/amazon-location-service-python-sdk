from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Strategy(str, Enum):
    """Determines how points are matched to the road network. MatchAny finds the nearest viable road segment, while
    MatchMostSignificantRoad prioritizes major roads."""

    MATCH_ANY = "MatchAny"
    MATCH_MOST_SIGNIFICANT_ROAD = "MatchMostSignificantRoad"

    __str__ = str.__str__


StrategyOrStr: TypeAlias = Annotated[Strategy | str, open_enum_validator(Strategy)]
