from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .waypoint_optimization_avoidance_area import (
    WaypointOptimizationAvoidanceArea,
    WaypointOptimizationAvoidanceAreaDict,
)


class WaypointOptimizationAvoidanceOptions(SdkBaseModel):
    areas: Optional[list[WaypointOptimizationAvoidanceArea]] = Field(default=UNSET, alias="Areas")
    """Areas to be avoided."""

    car_shuttle_trains: Optional[bool] = Field(default=UNSET, alias="CarShuttleTrains")
    """Avoidance options for cars-shuttles-trains."""

    controlled_access_highways: Optional[bool] = Field(default=UNSET, alias="ControlledAccessHighways")
    """Avoid controlled access highways while calculating the route."""

    dirt_roads: Optional[bool] = Field(default=UNSET, alias="DirtRoads")
    """Avoid dirt roads while calculating the route."""

    ferries: Optional[bool] = Field(default=UNSET, alias="Ferries")
    """Avoidance options for ferries."""

    toll_roads: Optional[bool] = Field(default=UNSET, alias="TollRoads")
    """Avoids roads where the specified toll transponders are the only mode of payment."""

    tunnels: Optional[bool] = Field(default=UNSET, alias="Tunnels")
    """Avoid tunnels while calculating the route."""

    u_turns: Optional[bool] = Field(default=UNSET, alias="UTurns")
    """Avoid U-turns for calculation on highways and motorways."""


class WaypointOptimizationAvoidanceOptionsDict(TypedDict):
    areas: NotRequired[list[WaypointOptimizationAvoidanceAreaDict]]
    car_shuttle_trains: NotRequired[bool]
    controlled_access_highways: NotRequired[bool]
    dirt_roads: NotRequired[bool]
    ferries: NotRequired[bool]
    toll_roads: NotRequired[bool]
    tunnels: NotRequired[bool]
    u_turns: NotRequired[bool]
