from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ZipClassificationCode(str, Enum):
    """The ZIP Classification Code, or in other words what type of postal code is it."""

    MILITARY = "Military"
    POST_OFFICE_BOXES = "PostOfficeBoxes"
    UNIQUE = "Unique"

    __str__ = str.__str__


ZipClassificationCodeOrStr: TypeAlias = Annotated[
    ZipClassificationCode | str, open_enum_validator(ZipClassificationCode)
]
