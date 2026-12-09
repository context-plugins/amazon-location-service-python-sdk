from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Traffic(str, Enum):
    ALL = "All"
    CONGESTION = "Congestion"

    __str__ = str.__str__


TrafficOrStr: TypeAlias = Annotated[Traffic | str, open_enum_validator(Traffic)]
