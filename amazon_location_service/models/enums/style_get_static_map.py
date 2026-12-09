from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StyleGetStaticMap(str, Enum):
    SATELLITE = "Satellite"
    STANDARD = "Standard"

    __str__ = str.__str__


StyleGetStaticMapOrStr: TypeAlias = Annotated[StyleGetStaticMap | str, open_enum_validator(StyleGetStaticMap)]
