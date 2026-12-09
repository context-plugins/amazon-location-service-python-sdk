from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.hazardous_cargo import HazardousCargoOrStr
from .enums.truck_type import TruckTypeOrStr
from .route_notice_detail_range import RouteNoticeDetailRange, RouteNoticeDetailRangeDict
from .route_weight_constraint import RouteWeightConstraint, RouteWeightConstraintDict
from .weight_per_axle_group import WeightPerAxleGroup, WeightPerAxleGroupDict


class RouteViolatedConstraints(SdkBaseModel):
    all_hazards_restricted: Optional[bool] = Field(default=UNSET, alias="AllHazardsRestricted")
    """This restriction applies to truck cargo, where the resulting route excludes roads on which hazardous materials
    are prohibited from being transported."""

    axle_count: Optional[RouteNoticeDetailRange] = Field(default=UNSET, alias="AxleCount")
    hazardous_cargos: list[HazardousCargoOrStr] = Field(alias="HazardousCargos")
    """List of Hazardous cargo contained in the vehicle."""

    max_height: Optional[int] = Field(default=UNSET, alias="MaxHeight")
    """The maximum height of the vehicle."""

    max_kpra_length: Optional[int] = Field(default=UNSET, alias="MaxKpraLength")
    """The maximum Kpra length of the vehicle. Unit: centimeters"""

    max_length: Optional[int] = Field(default=UNSET, alias="MaxLength")
    """The maximum length of the vehicle."""

    max_payload_capacity: Optional[int] = Field(default=UNSET, alias="MaxPayloadCapacity")
    """The maximum load capacity of the vehicle. Unit: kilograms"""

    max_weight: Optional[RouteWeightConstraint] = Field(default=UNSET, alias="MaxWeight")
    max_weight_per_axle: Optional[int] = Field(default=UNSET, alias="MaxWeightPerAxle")
    """The maximum weight per axle of the vehicle. Unit: kilograms"""

    max_weight_per_axle_group: Optional[WeightPerAxleGroup] = Field(default=UNSET, alias="MaxWeightPerAxleGroup")
    max_width: Optional[int] = Field(default=UNSET, alias="MaxWidth")
    """The maximum width of the vehicle."""

    occupancy: Optional[RouteNoticeDetailRange] = Field(default=UNSET, alias="Occupancy")
    restricted_times: Optional[str] = Field(default=UNSET, alias="RestrictedTimes")
    """Access radius restrictions based on time."""

    time_dependent: Optional[bool] = Field(default=UNSET, alias="TimeDependent")
    """The time dependent constraint."""

    trailer_count: Optional[RouteNoticeDetailRange] = Field(default=UNSET, alias="TrailerCount")
    travel_mode: Optional[bool] = Field(default=UNSET, alias="TravelMode")
    """Travel mode corresponding to the leg."""

    truck_road_type: Optional[str] = Field(default=UNSET, alias="TruckRoadType")
    """Truck road type identifiers. BK1 through BK4 apply only to Sweden. A2,A4,B2,B4,C,D,ET2,ET4 apply only to Mexico.
    There are currently no other supported values as of 26th April 2024."""

    truck_type: Optional[TruckTypeOrStr] = Field(default=UNSET, alias="TruckType")
    """The type of truck: LightTruck for smaller delivery vehicles, StraightTruck for rigid body trucks, or Tractor for
    tractor-trailer combinations."""

    tunnel_restriction_code: Optional[str] = Field(default=UNSET, alias="TunnelRestrictionCode")
    """The tunnel restriction code. Tunnel categories in this list indicate the restrictions which apply to certain
    tunnels in Great Britain. They relate to the types of dangerous goods that can be transported through them. Tunnel
    Category B Risk Level: Limited risk Restrictions: Few restrictions Tunnel Category C Risk Level: Medium risk
    Restrictions: Some restrictions Tunnel Category D Risk Level: High risk Restrictions: Many restrictions occur Tunnel
    Category E Risk Level: Very high risk Restrictions: Restricted tunnel"""


class RouteViolatedConstraintsDict(TypedDict):
    all_hazards_restricted: NotRequired[bool]
    axle_count: NotRequired[RouteNoticeDetailRangeDict]
    hazardous_cargos: list[HazardousCargoOrStr]
    max_height: NotRequired[int]
    max_kpra_length: NotRequired[int]
    max_length: NotRequired[int]
    max_payload_capacity: NotRequired[int]
    max_weight: NotRequired[RouteWeightConstraintDict]
    max_weight_per_axle: NotRequired[int]
    max_weight_per_axle_group: NotRequired[WeightPerAxleGroupDict]
    max_width: NotRequired[int]
    occupancy: NotRequired[RouteNoticeDetailRangeDict]
    restricted_times: NotRequired[str]
    time_dependent: NotRequired[bool]
    trailer_count: NotRequired[RouteNoticeDetailRangeDict]
    travel_mode: NotRequired[bool]
    truck_road_type: NotRequired[str]
    truck_type: NotRequired[TruckTypeOrStr]
    tunnel_restriction_code: NotRequired[str]
