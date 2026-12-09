from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.hazardous_cargo import HazardousCargoOrStr
from .enums.truck_type_waypoint_optimization_truck_options import TruckTypeWaypointOptimizationTruckOptionsOrStr
from .waypoint_optimization_trailer_options import (
    WaypointOptimizationTrailerOptions,
    WaypointOptimizationTrailerOptionsDict,
)


class WaypointOptimizationTruckOptions(SdkBaseModel):
    gross_weight: Optional[int] = Field(default=UNSET, alias="GrossWeight")
    """Gross weight of the vehicle including trailers, and goods at capacity. Unit: kilograms"""

    hazardous_cargos: Optional[list[HazardousCargoOrStr]] = Field(default=UNSET, alias="HazardousCargos")
    """List of Hazardous cargo contained in the vehicle."""

    height: Optional[int] = Field(default=UNSET, alias="Height")
    """Height of the vehicle. Unit: centimeters"""

    length: Optional[int] = Field(default=UNSET, alias="Length")
    """Length of the vehicle. Unit: centimeters"""

    trailer: Optional[WaypointOptimizationTrailerOptions] = Field(default=UNSET, alias="Trailer")
    truck_type: Optional[TruckTypeWaypointOptimizationTruckOptionsOrStr] = Field(default=UNSET, alias="TruckType")
    """The type of truck: LightTruck for smaller delivery vehicles, StraightTruck for rigid body trucks, or Tractor for
    tractor-trailer combinations."""

    tunnel_restriction_code: Optional[str] = Field(default=UNSET, alias="TunnelRestrictionCode")
    """The tunnel restriction code. Tunnel categories in this list indicate the restrictions which apply to certain
    tunnels in Great Britain. They relate to the types of dangerous goods that can be transported through them. Tunnel
    Category B Risk Level: Limited risk Restrictions: Few restrictions Tunnel Category C Risk Level: Medium risk
    Restrictions: Some restrictions Tunnel Category D Risk Level: High risk Restrictions: Many restrictions occur Tunnel
    Category E Risk Level: Very high risk Restrictions: Restricted tunnel"""

    weight_per_axle: Optional[int] = Field(default=UNSET, alias="WeightPerAxle")
    """Heaviest weight per axle irrespective of the axle type or the axle group. Meant for usage in countries where the
    differences in axle types or axle groups are not distinguished. Unit: kilograms"""

    width: Optional[int] = Field(default=UNSET, alias="Width")
    """Width of the vehicle. Unit: centimeters"""


class WaypointOptimizationTruckOptionsDict(TypedDict):
    gross_weight: NotRequired[int]
    hazardous_cargos: NotRequired[list[HazardousCargoOrStr]]
    height: NotRequired[int]
    length: NotRequired[int]
    trailer: NotRequired[WaypointOptimizationTrailerOptionsDict]
    truck_type: NotRequired[TruckTypeWaypointOptimizationTruckOptionsOrStr]
    tunnel_restriction_code: NotRequired[str]
    weight_per_axle: NotRequired[int]
    width: NotRequired[int]
