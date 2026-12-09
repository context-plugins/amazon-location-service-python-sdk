from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlaceTypeVariantUgwiod(str, Enum):
    """A PlaceType is a category that the result place must belong to."""

    COUNTRY = "Country"
    REGION = "Region"
    SUB_REGION = "SubRegion"
    LOCALITY = "Locality"
    DISTRICT = "District"
    SUB_DISTRICT = "SubDistrict"
    POSTAL_CODE = "PostalCode"
    BLOCK = "Block"
    SUB_BLOCK = "SubBlock"
    INTERSECTION = "Intersection"
    STREET = "Street"
    POINT_OF_INTEREST = "PointOfInterest"
    POINT_ADDRESS = "PointAddress"
    INTERPOLATED_ADDRESS = "InterpolatedAddress"
    SECONDARY_ADDRESS = "SecondaryAddress"
    INFERRED_SECONDARY_ADDRESS = "InferredSecondaryAddress"

    __str__ = str.__str__


PlaceTypeVariantUgwiodOrStr: TypeAlias = Annotated[
    PlaceTypeVariantUgwiod | str, open_enum_validator(PlaceTypeVariantUgwiod)
]
