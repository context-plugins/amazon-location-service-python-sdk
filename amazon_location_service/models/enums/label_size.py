from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LabelSize(str, Enum):
    SMALL = "Small"
    LARGE = "Large"

    __str__ = str.__str__


LabelSizeOrStr: TypeAlias = Annotated[LabelSize | str, open_enum_validator(LabelSize)]
