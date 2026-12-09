from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludePlaceTypeReverseGeocodeFilter(str, Enum):
    LOCALITY = "Locality"
    INTERSECTION = "Intersection"
    STREET = "Street"
    POINT_ADDRESS = "PointAddress"
    INTERPOLATED_ADDRESS = "InterpolatedAddress"
    SECONDARY_ADDRESS = "SecondaryAddress"
    POINT_OF_INTEREST = "PointOfInterest"

    __str__ = str.__str__


IncludePlaceTypeReverseGeocodeFilterOrStr: TypeAlias = Annotated[
    IncludePlaceTypeReverseGeocodeFilter | str, open_enum_validator(IncludePlaceTypeReverseGeocodeFilter)
]
