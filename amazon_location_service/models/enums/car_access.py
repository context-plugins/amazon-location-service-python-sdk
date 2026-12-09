from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CarAccess(str, Enum):
    ALLOWED = "Allowed"
    NO_THROUGH_TRAFFIC = "NoThroughTraffic"
    TOLL_ROAD = "TollRoad"

    __str__ = str.__str__


CarAccessOrStr: TypeAlias = Annotated[CarAccess | str, open_enum_validator(CarAccess)]
