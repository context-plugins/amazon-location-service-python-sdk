from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.usage_variant_fzkmpd import UsageVariantFzkmpdOrStr


class WaypointOptimizationTrafficOptions(SdkBaseModel):
    usage: Optional[UsageVariantFzkmpdOrStr] = Field(default=UNSET, alias="Usage")
    """Determines if traffic should be used or ignored while calculating the route. Default value: UseTrafficData"""


class WaypointOptimizationTrafficOptionsDict(TypedDict):
    usage: NotRequired[UsageVariantFzkmpdOrStr]
