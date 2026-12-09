from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Impact(str, Enum):
    """Impact corresponding to the issue. While Low impact notices can be safely ignored, High impact notices must be
    evaluated further to determine the impact."""

    HIGH = "High"
    LOW = "Low"

    __str__ = str.__str__


ImpactOrStr: TypeAlias = Annotated[Impact | str, open_enum_validator(Impact)]
