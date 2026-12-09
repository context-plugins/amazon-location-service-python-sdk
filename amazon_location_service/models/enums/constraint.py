from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Constraint(str, Enum):
    """The failed constraint."""

    ACCESS_HOURS = "AccessHours"
    APPOINTMENT_TIME = "AppointmentTime"
    BEFORE = "Before"
    HEADING = "Heading"
    SERVICE_DURATION = "ServiceDuration"
    SIDE_OF_STREET = "SideOfStreet"

    __str__ = str.__str__


ConstraintOrStr: TypeAlias = Annotated[Constraint | str, open_enum_validator(Constraint)]
