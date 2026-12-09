from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_route_weight_constraint import TypeRouteWeightConstraintOrStr


class RouteWeightConstraint(SdkBaseModel):
    type_: TypeRouteWeightConstraintOrStr = Field(alias="Type")
    """The type of constraint."""

    value: int = Field(alias="Value")
    """The constraint value. Unit: kilograms"""


class RouteWeightConstraintDict(TypedDict):
    type_: TypeRouteWeightConstraintOrStr
    value: int
