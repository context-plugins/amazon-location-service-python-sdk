from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VehicleCategory(str, Enum):
    """Vehicle category for toll cost calculation."""

    MINIBUS = "Minibus"

    __str__ = str.__str__


VehicleCategoryOrStr: TypeAlias = Annotated[VehicleCategory | str, open_enum_validator(VehicleCategory)]
