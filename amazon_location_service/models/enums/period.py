from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Period(str, Enum):
    """Validity period."""

    ANNUAL = "Annual"
    DAYS = "Days"
    EXTENDED_ANNUAL = "ExtendedAnnual"
    MINUTES = "Minutes"
    MONTHS = "Months"

    __str__ = str.__str__


PeriodOrStr: TypeAlias = Annotated[Period | str, open_enum_validator(Period)]
