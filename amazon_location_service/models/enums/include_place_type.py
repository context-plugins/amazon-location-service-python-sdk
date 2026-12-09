from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludePlaceType(str, Enum):
    LOCALITY = "Locality"
    POSTAL_CODE = "PostalCode"
    STREET = "Street"
    INTERSECTION = "Intersection"
    POINT_ADDRESS = "PointAddress"
    INTERPOLATED_ADDRESS = "InterpolatedAddress"
    COUNTRY = "Country"
    REGION = "Region"

    __str__ = str.__str__


IncludePlaceTypeOrStr: TypeAlias = Annotated[IncludePlaceType | str, open_enum_validator(IncludePlaceType)]
