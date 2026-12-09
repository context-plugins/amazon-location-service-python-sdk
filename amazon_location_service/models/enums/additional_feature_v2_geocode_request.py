from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalFeatureV2GeocodeRequest(str, Enum):
    TIME_ZONE = "TimeZone"
    ACCESS = "Access"
    SECONDARY_ADDRESSES = "SecondaryAddresses"
    INTERSECTIONS = "Intersections"

    __str__ = str.__str__


AdditionalFeatureV2GeocodeRequestOrStr: TypeAlias = Annotated[
    AdditionalFeatureV2GeocodeRequest | str, open_enum_validator(AdditionalFeatureV2GeocodeRequest)
]
