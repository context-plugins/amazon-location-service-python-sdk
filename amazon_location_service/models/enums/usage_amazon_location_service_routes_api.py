from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UsageAmazonLocationServiceRoutesApi(str, Enum):
    """Specifies how traffic data should be used when calculating routes. Default Value: UseTrafficData Traffic data
    usage depends on the time parameters in your route request: When Usage is set to UseTrafficData: If DepartNow is set
    to true, or if you specify DepartureTime or ArrivalTime, then all traffic data is considered (including live traffic
    and closures). If DepartNow, DepartureTime, and ArrivalTime are all unspecified, then only long-term closures are
    considered, regardless of this setting. When Usage is set to IgnoreTrafficData, then all traffic data is ignored
    regardless of the time parame"""

    IGNORE_TRAFFIC_DATA = "IgnoreTrafficData"
    USE_TRAFFIC_DATA = "UseTrafficData"

    __str__ = str.__str__


UsageAmazonLocationServiceRoutesApiOrStr: TypeAlias = Annotated[
    UsageAmazonLocationServiceRoutesApi | str, open_enum_validator(UsageAmazonLocationServiceRoutesApi)
]
