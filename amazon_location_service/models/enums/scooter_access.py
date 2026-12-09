from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScooterAccess(str, Enum):
    ALLOWED = "Allowed"
    NO_THROUGH_TRAFFIC = "NoThroughTraffic"
    TOLL_ROAD = "TollRoad"

    __str__ = str.__str__


ScooterAccessOrStr: TypeAlias = Annotated[ScooterAccess | str, open_enum_validator(ScooterAccess)]
