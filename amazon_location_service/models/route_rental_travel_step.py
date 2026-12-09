from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_exit import TypeExitOrStr
from .route_continue_step_details import RouteContinueStepDetails, RouteContinueStepDetailsDict
from .route_exit_step_details import RouteExitStepDetails, RouteExitStepDetailsDict
from .route_keep_step_details import RouteKeepStepDetails, RouteKeepStepDetailsDict
from .route_ramp_step_details import RouteRampStepDetails, RouteRampStepDetailsDict
from .route_roundabout_enter_step_details import RouteRoundaboutEnterStepDetails, RouteRoundaboutEnterStepDetailsDict
from .route_roundabout_exit_step_details import RouteRoundaboutExitStepDetails, RouteRoundaboutExitStepDetailsDict
from .route_roundabout_pass_step_details import RouteRoundaboutPassStepDetails, RouteRoundaboutPassStepDetailsDict
from .route_turn_step_details import RouteTurnStepDetails, RouteTurnStepDetailsDict
from .route_u_turn_step_details import RouteUTurnStepDetails, RouteUTurnStepDetailsDict


class RouteRentalTravelStep(SdkBaseModel):
    continue_step_details: Optional[RouteContinueStepDetails] = Field(default=UNSET, alias="ContinueStepDetails")
    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """Distance of the step. Unit: meters"""

    duration: int = Field(alias="Duration")
    """Duration of the step. Unit: seconds"""

    exit_step_details: Optional[RouteExitStepDetails] = Field(default=UNSET, alias="ExitStepDetails")
    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Offset in the leg geometry corresponding to the start of this step."""

    instruction: Optional[str] = Field(default=UNSET, alias="Instruction")
    """Brief description of the step in the requested language."""

    keep_step_details: Optional[RouteKeepStepDetails] = Field(default=UNSET, alias="KeepStepDetails")
    ramp_step_details: Optional[RouteRampStepDetails] = Field(default=UNSET, alias="RampStepDetails")
    roundabout_enter_step_details: Optional[RouteRoundaboutEnterStepDetails] = Field(
        default=UNSET, alias="RoundaboutEnterStepDetails"
    )
    roundabout_exit_step_details: Optional[RouteRoundaboutExitStepDetails] = Field(
        default=UNSET, alias="RoundaboutExitStepDetails"
    )
    roundabout_pass_step_details: Optional[RouteRoundaboutPassStepDetails] = Field(
        default=UNSET, alias="RoundaboutPassStepDetails"
    )
    turn_step_details: Optional[RouteTurnStepDetails] = Field(default=UNSET, alias="TurnStepDetails")
    type_: TypeExitOrStr = Field(alias="Type")
    """Type of the step."""

    u_turn_step_details: Optional[RouteUTurnStepDetails] = Field(default=UNSET, alias="UTurnStepDetails")


class RouteRentalTravelStepDict(TypedDict):
    continue_step_details: NotRequired[RouteContinueStepDetailsDict]
    distance: NotRequired[int]
    duration: int
    exit_step_details: NotRequired[RouteExitStepDetailsDict]
    geometry_offset: NotRequired[int]
    instruction: NotRequired[str]
    keep_step_details: NotRequired[RouteKeepStepDetailsDict]
    ramp_step_details: NotRequired[RouteRampStepDetailsDict]
    roundabout_enter_step_details: NotRequired[RouteRoundaboutEnterStepDetailsDict]
    roundabout_exit_step_details: NotRequired[RouteRoundaboutExitStepDetailsDict]
    roundabout_pass_step_details: NotRequired[RouteRoundaboutPassStepDetailsDict]
    turn_step_details: NotRequired[RouteTurnStepDetailsDict]
    type_: TypeExitOrStr
    u_turn_step_details: NotRequired[RouteUTurnStepDetailsDict]
