from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessibilityAttribute(str, Enum):
    WHEELCHAIR = "Wheelchair"

    __str__ = str.__str__


AccessibilityAttributeOrStr: TypeAlias = Annotated[
    AccessibilityAttribute | str, open_enum_validator(AccessibilityAttribute)
]
