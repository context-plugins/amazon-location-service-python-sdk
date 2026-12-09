from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScaleUnit(str, Enum):
    KILOMETERS = "Kilometers"
    KILOMETERS_MILES = "KilometersMiles"
    MILES = "Miles"
    MILES_KILOMETERS = "MilesKilometers"

    __str__ = str.__str__


ScaleUnitOrStr: TypeAlias = Annotated[ScaleUnit | str, open_enum_validator(ScaleUnit)]
