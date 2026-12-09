from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnabledFor(str, Enum):
    FIRST_LEG = "FirstLeg"
    LAST_LEG = "LastLeg"
    ENTIRE_ROUTE = "EntireRoute"
    NONE = "None"

    __str__ = str.__str__


EnabledForOrStr: TypeAlias = Annotated[EnabledFor | str, open_enum_validator(EnabledFor)]
