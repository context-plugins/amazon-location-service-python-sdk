from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePlacement(str, Enum):
    """Defines if the street type is before or after the base name."""

    BEFORE_BASE_NAME = "BeforeBaseName"
    AFTER_BASE_NAME = "AfterBaseName"

    __str__ = str.__str__


TypePlacementOrStr: TypeAlias = Annotated[TypePlacement | str, open_enum_validator(TypePlacement)]
