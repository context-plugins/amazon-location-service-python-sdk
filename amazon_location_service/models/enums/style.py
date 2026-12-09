from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Style(str, Enum):
    STANDARD = "Standard"
    MONOCHROME = "Monochrome"
    HYBRID = "Hybrid"
    SATELLITE = "Satellite"

    __str__ = str.__str__


StyleOrStr: TypeAlias = Annotated[Style | str, open_enum_validator(Style)]
