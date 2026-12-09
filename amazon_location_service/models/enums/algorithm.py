from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Algorithm(str, Enum):
    """The algorithm to be used. DrivingDistance assigns all the waypoints that are within driving distance of each
    other into a single cluster. TopologySegment assigns all the waypoints that are within the same topology segment
    into a single cluster. A Topology segment is a linear stretch of road between two junctions."""

    DRIVING_DISTANCE = "DrivingDistance"
    TOPOLOGY_SEGMENT = "TopologySegment"

    __str__ = str.__str__


AlgorithmOrStr: TypeAlias = Annotated[Algorithm | str, open_enum_validator(Algorithm)]
