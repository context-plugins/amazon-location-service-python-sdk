from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_route_vehicle_travel_step import TypeRouteVehicleTravelStepOrStr
from .localized_string import LocalizedString, LocalizedStringDict
from .route_continue_highway_step_details import RouteContinueHighwayStepDetails, RouteContinueHighwayStepDetailsDict
from .route_continue_step_details import RouteContinueStepDetails, RouteContinueStepDetailsDict
from .route_enter_highway_step_details import RouteEnterHighwayStepDetails, RouteEnterHighwayStepDetailsDict
from .route_exit_step_details import RouteExitStepDetails, RouteExitStepDetailsDict
from .route_keep_step_details import RouteKeepStepDetails, RouteKeepStepDetailsDict
from .route_ramp_step_details import RouteRampStepDetails, RouteRampStepDetailsDict
from .route_road import RouteRoad, RouteRoadDict
from .route_roundabout_enter_step_details import RouteRoundaboutEnterStepDetails, RouteRoundaboutEnterStepDetailsDict
from .route_roundabout_exit_step_details import RouteRoundaboutExitStepDetails, RouteRoundaboutExitStepDetailsDict
from .route_roundabout_pass_step_details import RouteRoundaboutPassStepDetails, RouteRoundaboutPassStepDetailsDict
from .route_signpost import RouteSignpost, RouteSignpostDict
from .route_turn_step_details import RouteTurnStepDetails, RouteTurnStepDetailsDict
from .route_u_turn_step_details import RouteUTurnStepDetails, RouteUTurnStepDetailsDict


class RouteVehicleTravelStep(SdkBaseModel):
    continue_highway_step_details: Optional[RouteContinueHighwayStepDetails] = Field(
        default=UNSET, alias="ContinueHighwayStepDetails"
    )
    continue_step_details: Optional[RouteContinueStepDetails] = Field(default=UNSET, alias="ContinueStepDetails")
    current_road: Optional[RouteRoad] = Field(default=UNSET, alias="CurrentRoad")
    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """Distance of the step."""

    duration: int = Field(alias="Duration")
    """Duration of the step. Unit: seconds"""

    enter_highway_step_details: Optional[RouteEnterHighwayStepDetails] = Field(
        default=UNSET, alias="EnterHighwayStepDetails"
    )
    exit_number: Optional[list[LocalizedString]] = Field(default=UNSET, alias="ExitNumber")
    """Exit number of the road exit, if applicable."""

    exit_step_details: Optional[RouteExitStepDetails] = Field(default=UNSET, alias="ExitStepDetails")
    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Offset in the leg geometry corresponding to the start of this step."""

    instruction: Optional[str] = Field(default=UNSET, alias="Instruction")
    """Brief description of the step in the requested language. Only available when the TravelStepType is Default."""

    keep_step_details: Optional[RouteKeepStepDetails] = Field(default=UNSET, alias="KeepStepDetails")
    next_road: Optional[RouteRoad] = Field(default=UNSET, alias="NextRoad")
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
    signpost: Optional[RouteSignpost] = Field(default=UNSET, alias="Signpost")
    turn_step_details: Optional[RouteTurnStepDetails] = Field(default=UNSET, alias="TurnStepDetails")
    type_: TypeRouteVehicleTravelStepOrStr = Field(alias="Type")
    """Type of the step."""

    u_turn_step_details: Optional[RouteUTurnStepDetails] = Field(default=UNSET, alias="UTurnStepDetails")


class RouteVehicleTravelStepDict(TypedDict):
    continue_highway_step_details: NotRequired[RouteContinueHighwayStepDetailsDict]
    continue_step_details: NotRequired[RouteContinueStepDetailsDict]
    current_road: NotRequired[RouteRoadDict]
    distance: NotRequired[int]
    duration: int
    enter_highway_step_details: NotRequired[RouteEnterHighwayStepDetailsDict]
    exit_number: NotRequired[list[LocalizedStringDict]]
    exit_step_details: NotRequired[RouteExitStepDetailsDict]
    geometry_offset: NotRequired[int]
    instruction: NotRequired[str]
    keep_step_details: NotRequired[RouteKeepStepDetailsDict]
    next_road: NotRequired[RouteRoadDict]
    ramp_step_details: NotRequired[RouteRampStepDetailsDict]
    roundabout_enter_step_details: NotRequired[RouteRoundaboutEnterStepDetailsDict]
    roundabout_exit_step_details: NotRequired[RouteRoundaboutExitStepDetailsDict]
    roundabout_pass_step_details: NotRequired[RouteRoundaboutPassStepDetailsDict]
    signpost: NotRequired[RouteSignpostDict]
    turn_step_details: NotRequired[RouteTurnStepDetailsDict]
    type_: TypeRouteVehicleTravelStepOrStr
    u_turn_step_details: NotRequired[RouteUTurnStepDetailsDict]
