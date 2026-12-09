from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TruckAccess(str, Enum):
    ALLOWED = "Allowed"
    NO_THROUGH_TRAFFIC = "NoThroughTraffic"
    TOLL_ROAD = "TollRoad"

    __str__ = str.__str__


TruckAccessOrStr: TypeAlias = Annotated[TruckAccess | str, open_enum_validator(TruckAccess)]
