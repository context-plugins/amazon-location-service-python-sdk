from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstructionsMeasurementSystem(str, Enum):
    """Measurement system to be used for instructions within steps in the response."""

    METRIC = "Metric"
    IMPERIAL = "Imperial"

    __str__ = str.__str__


InstructionsMeasurementSystemOrStr: TypeAlias = Annotated[
    InstructionsMeasurementSystem | str, open_enum_validator(InstructionsMeasurementSystem)
]
