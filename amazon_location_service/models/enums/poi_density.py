from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PoiDensity(str, Enum):
    OFF = "Off"
    VERY_SPARSE = "VerySparse"
    SPARSE = "Sparse"
    DEFAULT = "Default"
    DENSE = "Dense"
    VERY_DENSE = "VeryDense"

    __str__ = str.__str__


PoiDensityOrStr: TypeAlias = Annotated[PoiDensity | str, open_enum_validator(PoiDensity)]
