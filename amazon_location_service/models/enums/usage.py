from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Usage(str, Enum):
    """Controls whether traffic data is used in calculations. UseTrafficData considers both real-time congestion and
    historical patterns, while IgnoreTrafficData calculates routes based solely on road types and speed limits. Using
    traffic data provides more accurate real-world estimates but may produce different results at different times of
    day. Default value: UseTrafficData"""

    IGNORE_TRAFFIC_DATA = "IgnoreTrafficData"
    USE_TRAFFIC_DATA = "UseTrafficData"

    __str__ = str.__str__


UsageOrStr: TypeAlias = Annotated[Usage | str, open_enum_validator(Usage)]
