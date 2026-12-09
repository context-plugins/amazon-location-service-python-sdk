from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UsageVariantFzkmpd(str, Enum):
    """Determines if traffic should be used or ignored while calculating the route. Default value: UseTrafficData"""

    IGNORE_TRAFFIC_DATA = "IgnoreTrafficData"
    USE_TRAFFIC_DATA = "UseTrafficData"

    __str__ = str.__str__


UsageVariantFzkmpdOrStr: TypeAlias = Annotated[UsageVariantFzkmpd | str, open_enum_validator(UsageVariantFzkmpd)]
