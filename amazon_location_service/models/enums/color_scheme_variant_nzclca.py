from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ColorSchemeVariantNzclca(str, Enum):
    LIGHT = "Light"
    DARK = "Dark"

    __str__ = str.__str__


ColorSchemeVariantNzclcaOrStr: TypeAlias = Annotated[
    ColorSchemeVariantNzclca | str, open_enum_validator(ColorSchemeVariantNzclca)
]
