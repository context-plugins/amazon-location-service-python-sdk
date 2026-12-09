from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Wheelchair(str, Enum):
    """Wheelchair accessibility status."""

    AVAILABLE = "Available"
    LIMITED = "Limited"
    UNAVAILABLE = "Unavailable"
    UNKNOWN = "Unknown"

    __str__ = str.__str__


WheelchairOrStr: TypeAlias = Annotated[Wheelchair | str, open_enum_validator(Wheelchair)]
