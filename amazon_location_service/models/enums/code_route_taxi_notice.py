from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeRouteTaxiNotice(str, Enum):
    """Code corresponding to the issue."""

    ACCURATE_POLYLINE_UNAVAILABLE = "AccuratePolylineUnavailable"
    OTHER = "Other"

    __str__ = str.__str__


CodeRouteTaxiNoticeOrStr: TypeAlias = Annotated[CodeRouteTaxiNotice | str, open_enum_validator(CodeRouteTaxiNotice)]
