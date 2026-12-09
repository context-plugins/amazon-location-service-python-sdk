from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeRouteTaxiTransportModeDetails(str, Enum):
    """Mode of the taxi transport."""

    ALL = "All"
    CAR = "Car"

    __str__ = str.__str__


ModeRouteTaxiTransportModeDetailsOrStr: TypeAlias = Annotated[
    ModeRouteTaxiTransportModeDetails | str, open_enum_validator(ModeRouteTaxiTransportModeDetails)
]
