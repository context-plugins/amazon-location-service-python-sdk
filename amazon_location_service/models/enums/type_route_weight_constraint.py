from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRouteWeightConstraint(str, Enum):
    """The type of constraint."""

    CURRENT = "Current"
    GROSS = "Gross"
    UNKNOWN = "Unknown"

    __str__ = str.__str__


TypeRouteWeightConstraintOrStr: TypeAlias = Annotated[
    TypeRouteWeightConstraint | str, open_enum_validator(TypeRouteWeightConstraint)
]
