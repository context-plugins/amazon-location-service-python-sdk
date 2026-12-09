from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRouteTransitPlace(str, Enum):
    """The type of the place."""

    STATION = "Station"

    __str__ = str.__str__


TypeRouteTransitPlaceOrStr: TypeAlias = Annotated[
    TypeRouteTransitPlace | str, open_enum_validator(TypeRouteTransitPlace)
]
