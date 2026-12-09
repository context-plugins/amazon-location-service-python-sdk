from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TreatServiceTimeAs(str, Enum):
    """If the service time provided at a waypoint/destination should be considered as rest or work. This contributes to
    the total time breakdown returned within the response."""

    REST = "Rest"
    WORK = "Work"

    __str__ = str.__str__


TreatServiceTimeAsOrStr: TypeAlias = Annotated[TreatServiceTimeAs | str, open_enum_validator(TreatServiceTimeAs)]
