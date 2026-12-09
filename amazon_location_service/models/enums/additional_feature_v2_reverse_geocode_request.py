from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalFeatureV2ReverseGeocodeRequest(str, Enum):
    TIME_ZONE = "TimeZone"
    ACCESS = "Access"
    INTERSECTIONS = "Intersections"

    __str__ = str.__str__


AdditionalFeatureV2ReverseGeocodeRequestOrStr: TypeAlias = Annotated[
    AdditionalFeatureV2ReverseGeocodeRequest | str, open_enum_validator(AdditionalFeatureV2ReverseGeocodeRequest)
]
