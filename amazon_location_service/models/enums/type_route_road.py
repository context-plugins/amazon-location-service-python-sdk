from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRouteRoad(str, Enum):
    """The type of road."""

    HIGHWAY = "Highway"
    RURAL = "Rural"
    URBAN = "Urban"

    __str__ = str.__str__


TypeRouteRoadOrStr: TypeAlias = Annotated[TypeRouteRoad | str, open_enum_validator(TypeRouteRoad)]
