from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_charge_step_details import RouteChargeStepDetails, RouteChargeStepDetailsDict


class RouteVehicleAfterTravelStep(SdkBaseModel):
    charge_step_details: Optional[RouteChargeStepDetails] = Field(default=UNSET, alias="ChargeStepDetails")
    duration: int = Field(alias="Duration")
    """Duration of the step. Unit: seconds"""

    instruction: Optional[str] = Field(default=UNSET, alias="Instruction")
    """Brief description of the step in the requested language. Only available when the TravelStepType is Default."""

    type_: Literal["Park"] = Field(default="Park", alias="Type")
    """Type of the step."""


class RouteVehicleAfterTravelStepDict(TypedDict):
    charge_step_details: NotRequired[RouteChargeStepDetailsDict]
    duration: int
    instruction: NotRequired[str]
    type_: Literal["Park"]
