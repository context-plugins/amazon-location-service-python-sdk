from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    """Code corresponding to the issue."""

    TRACE_POINTS_HEADING_IGNORED = "TracePointsHeadingIgnored"
    TRACE_POINTS_IGNORED = "TracePointsIgnored"
    TRACE_POINTS_MOVED_BY_LARGE_DISTANCE = "TracePointsMovedByLargeDistance"
    TRACE_POINTS_NOT_MATCHED = "TracePointsNotMatched"
    TRACE_POINTS_OUT_OF_SEQUENCE = "TracePointsOutOfSequence"
    TRACE_POINTS_SPEED_ESTIMATED = "TracePointsSpeedEstimated"
    TRACE_POINTS_SPEED_IGNORED = "TracePointsSpeedIgnored"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]
