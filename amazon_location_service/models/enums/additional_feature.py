from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalFeature(str, Enum):
    CONTOUR_LINES = "ContourLines"
    HILLSHADE = "Hillshade"
    LOGISTICS = "Logistics"
    TRANSIT = "Transit"

    __str__ = str.__str__


AdditionalFeatureOrStr: TypeAlias = Annotated[AdditionalFeature | str, open_enum_validator(AdditionalFeature)]
