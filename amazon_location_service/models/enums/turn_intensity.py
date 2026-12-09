from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TurnIntensity(str, Enum):
    """Intensity of the turn."""

    SHARP = "Sharp"
    SLIGHT = "Slight"
    TYPICAL = "Typical"

    __str__ = str.__str__


TurnIntensityOrStr: TypeAlias = Annotated[TurnIntensity | str, open_enum_validator(TurnIntensity)]
