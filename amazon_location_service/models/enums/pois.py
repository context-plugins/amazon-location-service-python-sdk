from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Pois(str, Enum):
    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


PoisOrStr: TypeAlias = Annotated[Pois | str, open_enum_validator(Pois)]
