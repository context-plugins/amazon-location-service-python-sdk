from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Error(str, Enum):
    """Error code that occurred during calculation of the route."""

    NO_MATCH = "NoMatch"
    NO_MATCH_DESTINATION = "NoMatchDestination"
    NO_MATCH_ORIGIN = "NoMatchOrigin"
    NO_ROUTE = "NoRoute"
    OUT_OF_BOUNDS = "OutOfBounds"
    OUT_OF_BOUNDS_DESTINATION = "OutOfBoundsDestination"
    OUT_OF_BOUNDS_ORIGIN = "OutOfBoundsOrigin"
    OTHER = "Other"
    VIOLATION = "Violation"

    __str__ = str.__str__


ErrorOrStr: TypeAlias = Annotated[Error | str, open_enum_validator(Error)]
