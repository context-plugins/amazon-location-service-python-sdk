from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RailwayCrossing(str, Enum):
    """Attributes corresponding to a railway crossing. The gate is present at the end of the returned span."""

    PROTECTED = "Protected"
    UNPROTECTED = "Unprotected"

    __str__ = str.__str__


RailwayCrossingOrStr: TypeAlias = Annotated[RailwayCrossing | str, open_enum_validator(RailwayCrossing)]
