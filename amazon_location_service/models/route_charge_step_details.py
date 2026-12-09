from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteChargeStepDetails(SdkBaseModel):
    arrival_charge: Optional[float] = Field(default=UNSET, alias="ArrivalCharge")
    """Estimated vehicle battery charge before this step (in kWh)."""

    consumable_power: Optional[float] = Field(default=UNSET, alias="ConsumablePower")
    """Maximum charging power available to the vehicle. Unit: KwH"""

    desired_charge: Optional[float] = Field(default=UNSET, alias="DesiredCharge")
    """Details that are specific to a Charge step. Unit: KwH"""


class RouteChargeStepDetailsDict(TypedDict):
    arrival_charge: NotRequired[float]
    consumable_power: NotRequired[float]
    desired_charge: NotRequired[float]
