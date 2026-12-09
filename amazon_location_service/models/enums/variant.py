from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Variant(str, Enum):
    DEFAULT = "Default"

    __str__ = str.__str__


VariantOrStr: TypeAlias = Annotated[Variant | str, open_enum_validator(Variant)]
