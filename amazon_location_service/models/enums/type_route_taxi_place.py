from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRouteTaxiPlace(str, Enum):
    """The type of the place."""

    ACCESS_POINT = "AccessPoint"
    STATION = "Station"

    __str__ = str.__str__


TypeRouteTaxiPlaceOrStr: TypeAlias = Annotated[TypeRouteTaxiPlace | str, open_enum_validator(TypeRouteTaxiPlace)]
