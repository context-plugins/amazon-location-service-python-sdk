from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutesV0CalculatorsRequestUpdateRouteCalculator(SdkBaseModel):
    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. If included, the only allowed value is RequestBasedUsage."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Updates the description for the route calculator resource."""


class RoutesV0CalculatorsRequestUpdateRouteCalculatorDict(TypedDict):
    pricing_plan: NotRequired[str]
    description: NotRequired[str]
