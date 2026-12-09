from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Terrain(str, Enum):
    HILLSHADE = "Hillshade"
    TERRAIN3_D = "Terrain3D"

    __str__ = str.__str__


TerrainOrStr: TypeAlias = Annotated[Terrain | str, open_enum_validator(Terrain)]
