from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.usage import UsageOrStr


class IsolineTrafficOptions(SdkBaseModel):
    flow_event_threshold_override: Optional[int] = Field(default=UNSET, alias="FlowEventThresholdOverride")
    """The duration in seconds that real-time congestion data is considered valid before reverting to historical traffic
    patterns. This helps balance between using current conditions and more predictable historical data when calculating
    travel times. Unit: seconds"""

    usage: Optional[UsageOrStr] = Field(default=UNSET, alias="Usage")
    """Controls whether traffic data is used in calculations. UseTrafficData considers both real-time congestion and
    historical patterns, while IgnoreTrafficData calculates routes based solely on road types and speed limits. Using
    traffic data provides more accurate real-world estimates but may produce different results at different times of
    day. Default value: UseTrafficData"""


class IsolineTrafficOptionsDict(TypedDict):
    flow_event_threshold_override: NotRequired[int]
    usage: NotRequired[UsageOrStr]
