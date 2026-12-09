from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .waypoint_optimization_failed_constraint import (
    WaypointOptimizationFailedConstraint,
    WaypointOptimizationFailedConstraintDict,
)


class WaypointOptimizationImpedingWaypoint(SdkBaseModel):
    failed_constraints: list[WaypointOptimizationFailedConstraint] = Field(alias="FailedConstraints")
    """Failed constraints for an impeding waypoint."""

    id: str = Field(alias="Id")
    """The waypoint Id."""

    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""


class WaypointOptimizationImpedingWaypointDict(TypedDict):
    failed_constraints: list[WaypointOptimizationFailedConstraintDict]
    id: str
    position: list[float]
