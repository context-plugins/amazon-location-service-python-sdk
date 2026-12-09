from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.usage_amazon_location_service_routes_api import UsageAmazonLocationServiceRoutesApiOrStr


class RouteTrafficOptions(SdkBaseModel):
    flow_event_threshold_override: Optional[int] = Field(default=UNSET, alias="FlowEventThresholdOverride")
    """Duration for which flow traffic is considered valid. For this period, the flow traffic is used over historical
    traffic data. Flow traffic refers to congestion, which changes very quickly. Duration in seconds for which flow
    traffic event would be considered valid. While flow traffic event is valid it will be used over the historical
    traffic data."""

    usage: Optional[UsageAmazonLocationServiceRoutesApiOrStr] = Field(default=UNSET, alias="Usage")
    """Specifies how traffic data should be used when calculating routes. Default Value: UseTrafficData Traffic data
    usage depends on the time parameters in your route request: When Usage is set to UseTrafficData: If DepartNow is set
    to true, or if you specify DepartureTime or ArrivalTime, then all traffic data is considered (including live traffic
    and closures). If DepartNow, DepartureTime, and ArrivalTime are all unspecified, then only long-term closures are
    considered, regardless of this setting. When Usage is set to IgnoreTrafficData, then all traffic data is ignored
    regardless of the time parame"""


class RouteTrafficOptionsDict(TypedDict):
    flow_event_threshold_override: NotRequired[int]
    usage: NotRequired[UsageAmazonLocationServiceRoutesApiOrStr]
