from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludePlaceTypeGeocodeFilter(str, Enum):
    LOCALITY = "Locality"
    POSTAL_CODE = "PostalCode"
    INTERSECTION = "Intersection"
    STREET = "Street"
    POINT_ADDRESS = "PointAddress"
    INTERPOLATED_ADDRESS = "InterpolatedAddress"
    SECONDARY_ADDRESS = "SecondaryAddress"
    POINT_OF_INTEREST = "PointOfInterest"
    COUNTRY = "Country"
    REGION = "Region"

    __str__ = str.__str__


IncludePlaceTypeGeocodeFilterOrStr: TypeAlias = Annotated[
    IncludePlaceTypeGeocodeFilter | str, open_enum_validator(IncludePlaceTypeGeocodeFilter)
]
