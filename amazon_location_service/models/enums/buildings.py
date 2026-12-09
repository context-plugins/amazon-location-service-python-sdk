from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Buildings(str, Enum):
    BUILDINGS3_D = "Buildings3D"

    __str__ = str.__str__


BuildingsOrStr: TypeAlias = Annotated[Buildings | str, open_enum_validator(Buildings)]
