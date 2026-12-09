from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.constraint import ConstraintOrStr


class WaypointOptimizationFailedConstraint(SdkBaseModel):
    constraint: Optional[ConstraintOrStr] = Field(default=UNSET, alias="Constraint")
    """The failed constraint."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """Reason for the failed constraint."""


class WaypointOptimizationFailedConstraintDict(TypedDict):
    constraint: NotRequired[ConstraintOrStr]
    reason: NotRequired[str]
