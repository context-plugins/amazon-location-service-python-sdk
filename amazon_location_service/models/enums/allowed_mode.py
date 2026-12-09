from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowedMode(str, Enum):
    ALL = "All"
    CAR = "Car"

    __str__ = str.__str__


AllowedModeOrStr: TypeAlias = Annotated[AllowedMode | str, open_enum_validator(AllowedMode)]
