from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContourDensity(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


ContourDensityOrStr: TypeAlias = Annotated[ContourDensity | str, open_enum_validator(ContourDensity)]
