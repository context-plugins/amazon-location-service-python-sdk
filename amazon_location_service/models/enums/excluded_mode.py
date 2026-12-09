from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExcludedMode(str, Enum):
    ALL = "All"
    CAR = "Car"

    __str__ = str.__str__


ExcludedModeOrStr: TypeAlias = Annotated[ExcludedMode | str, open_enum_validator(ExcludedMode)]
