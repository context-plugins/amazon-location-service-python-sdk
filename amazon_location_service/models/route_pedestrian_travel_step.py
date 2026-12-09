from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_route_pedestrian_travel_step import TypeRoutePedestrianTravelStepOrStr
from .localized_string import LocalizedString, LocalizedStringDict
from .route_continue_step_details import RouteContinueStepDetails, RouteContinueStepDetailsDict
from .route_keep_step_details import RouteKeepStepDetails, RouteKeepStepDetailsDict
from .route_road import RouteRoad, RouteRoadDict
from .route_roundabout_enter_step_details import RouteRoundaboutEnterStepDetails, RouteRoundaboutEnterStepDetailsDict
from .route_roundabout_exit_step_details import RouteRoundaboutExitStepDetails, RouteRoundaboutExitStepDetailsDict
from .route_roundabout_pass_step_details import RouteRoundaboutPassStepDetails, RouteRoundaboutPassStepDetailsDict
from .route_signpost import RouteSignpost, RouteSignpostDict
from .route_turn_step_details import RouteTurnStepDetails, RouteTurnStepDetailsDict


class RoutePedestrianTravelStep(SdkBaseModel):
    continue_step_details: Optional[RouteContinueStepDetails] = Field(default=UNSET, alias="ContinueStepDetails")
    current_road: Optional[RouteRoad] = Field(default=UNSET, alias="CurrentRoad")
    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """Distance of the step."""

    duration: int = Field(alias="Duration")
    """Duration of the step. Unit: seconds"""

    exit_number: Optional[list[LocalizedString]] = Field(default=UNSET, alias="ExitNumber")
    """Exit number of the road exit, if applicable."""

    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Offset in the leg geometry corresponding to the start of this step."""

    instruction: Optional[str] = Field(default=UNSET, alias="Instruction")
    """Brief description of the step in the requested language. Only available when the TravelStepType is Default."""

    keep_step_details: Optional[RouteKeepStepDetails] = Field(default=UNSET, alias="KeepStepDetails")
    next_road: Optional[RouteRoad] = Field(default=UNSET, alias="NextRoad")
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
    type_: TypeRoutePedestrianTravelStepOrStr = Field(alias="Type")
    """Type of the step."""


class RoutePedestrianTravelStepDict(TypedDict):
    continue_step_details: NotRequired[RouteContinueStepDetailsDict]
    current_road: NotRequired[RouteRoadDict]
    distance: NotRequired[int]
    duration: int
    exit_number: NotRequired[list[LocalizedStringDict]]
    geometry_offset: NotRequired[int]
    instruction: NotRequired[str]
    keep_step_details: NotRequired[RouteKeepStepDetailsDict]
    next_road: NotRequired[RouteRoadDict]
    roundabout_enter_step_details: NotRequired[RouteRoundaboutEnterStepDetailsDict]
    roundabout_exit_step_details: NotRequired[RouteRoundaboutExitStepDetailsDict]
    roundabout_pass_step_details: NotRequired[RouteRoundaboutPassStepDetailsDict]
    signpost: NotRequired[RouteSignpostDict]
    turn_step_details: NotRequired[RouteTurnStepDetailsDict]
    type_: TypeRoutePedestrianTravelStepOrStr
