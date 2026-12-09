from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.usage_variant_fzkmpd import UsageVariantFzkmpdOrStr


class RouteMatrixTrafficOptions(SdkBaseModel):
    flow_event_threshold_override: Optional[int] = Field(default=UNSET, alias="FlowEventThresholdOverride")
    """Duration for which flow traffic is considered valid. For this period, the flow traffic is used over historical
    traffic data. Flow traffic refers to congestion, which changes very quickly. Duration in seconds for which flow
    traffic event would be considered valid. While flow traffic event is valid it will be used over the historical
    traffic data."""

    usage: Optional[UsageVariantFzkmpdOrStr] = Field(default=UNSET, alias="Usage")
    """Determines if traffic should be used or ignored while calculating the route. Default value: UseTrafficData"""


class RouteMatrixTrafficOptionsDict(TypedDict):
    flow_event_threshold_override: NotRequired[int]
    usage: NotRequired[UsageVariantFzkmpdOrStr]
