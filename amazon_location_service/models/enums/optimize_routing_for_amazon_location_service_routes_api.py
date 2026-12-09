from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptimizeRoutingForAmazonLocationServiceRoutesApi(str, Enum):
    """Controls the trade-off between achieving the shortest travel time (FastestRoute) and achieving the shortest
    physical distance ((ShortestRoute) when calculating each route in the matrix. Default value: FastestRoute"""

    FASTEST_ROUTE = "FastestRoute"
    SHORTEST_ROUTE = "ShortestRoute"

    __str__ = str.__str__


OptimizeRoutingForAmazonLocationServiceRoutesApiOrStr: TypeAlias = Annotated[
    OptimizeRoutingForAmazonLocationServiceRoutesApi | str,
    open_enum_validator(OptimizeRoutingForAmazonLocationServiceRoutesApi),
]
