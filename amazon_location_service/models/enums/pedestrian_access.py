from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PedestrianAccess(str, Enum):
    ALLOWED = "Allowed"
    INDOORS = "Indoors"
    NO_THROUGH_TRAFFIC = "NoThroughTraffic"
    PARK = "Park"
    STAIRS = "Stairs"
    TOLL_ROAD = "TollRoad"

    __str__ = str.__str__


PedestrianAccessOrStr: TypeAlias = Annotated[PedestrianAccess | str, open_enum_validator(PedestrianAccess)]
