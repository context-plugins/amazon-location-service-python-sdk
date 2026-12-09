from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlaceType(str, Enum):
    """PlaceType describes the type of result entry returned."""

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


PlaceTypeOrStr: TypeAlias = Annotated[PlaceType | str, open_enum_validator(PlaceType)]
