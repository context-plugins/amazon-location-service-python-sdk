from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.engine_type_route_truck_options import EngineTypeRouteTruckOptionsOrStr
from .enums.hazardous_cargo import HazardousCargoOrStr
from .enums.truck_type import TruckTypeOrStr
from .route_trailer_options import RouteTrailerOptions, RouteTrailerOptionsDict
from .route_vehicle_license_plate import RouteVehicleLicensePlate, RouteVehicleLicensePlateDict
from .weight_per_axle_group import WeightPerAxleGroup, WeightPerAxleGroupDict


class RouteTruckOptions(SdkBaseModel):
    axle_count: Optional[int] = Field(default=UNSET, alias="AxleCount")
    """Total number of axles of the vehicle."""

    engine_type: Optional[EngineTypeRouteTruckOptionsOrStr] = Field(default=UNSET, alias="EngineType")
    """Engine type of the vehicle."""

    gross_weight: Optional[int] = Field(default=UNSET, alias="GrossWeight")
    """Gross weight of the vehicle including trailers, and goods at capacity. Unit: kilograms"""

    hazardous_cargos: Optional[list[HazardousCargoOrStr]] = Field(default=UNSET, alias="HazardousCargos")
    """List of Hazardous cargo contained in the vehicle."""

    height: Optional[int] = Field(default=UNSET, alias="Height")
    """Height of the vehicle. Unit: centimeters"""

    height_above_first_axle: Optional[int] = Field(default=UNSET, alias="HeightAboveFirstAxle")
    """Height of the vehicle above its first axle. Unit: centimeters"""

    kpra_length: Optional[int] = Field(default=UNSET, alias="KpraLength")
    """Kingpin to rear axle length of the vehicle. Unit: centimeters"""

    length: Optional[int] = Field(default=UNSET, alias="Length")
    """Length of the vehicle. Unit: c"""

    license_plate: Optional[RouteVehicleLicensePlate] = Field(default=UNSET, alias="LicensePlate")
    max_speed: Optional[float] = Field(default=UNSET, alias="MaxSpeed")
    """Maximum speed Unit: kilometers per hour"""

    occupancy: Optional[int] = Field(default=UNSET, alias="Occupancy")
    """The number of occupants in the vehicle. Default value: 1"""

    payload_capacity: Optional[int] = Field(default=UNSET, alias="PayloadCapacity")
    """Payload capacity of the vehicle and trailers attached. Unit: kilograms"""

    tire_count: Optional[int] = Field(default=UNSET, alias="TireCount")
    """Number of tires on the vehicle."""

    trailer: Optional[RouteTrailerOptions] = Field(default=UNSET, alias="Trailer")
    truck_type: Optional[TruckTypeOrStr] = Field(default=UNSET, alias="TruckType")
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

    weight_per_axle_group: Optional[WeightPerAxleGroup] = Field(default=UNSET, alias="WeightPerAxleGroup")
    width: Optional[int] = Field(default=UNSET, alias="Width")
    """Width of the vehicle. Unit: centimeters"""


class RouteTruckOptionsDict(TypedDict):
    axle_count: NotRequired[int]
    engine_type: NotRequired[EngineTypeRouteTruckOptionsOrStr]
    gross_weight: NotRequired[int]
    hazardous_cargos: NotRequired[list[HazardousCargoOrStr]]
    height: NotRequired[int]
    height_above_first_axle: NotRequired[int]
    kpra_length: NotRequired[int]
    length: NotRequired[int]
    license_plate: NotRequired[RouteVehicleLicensePlateDict]
    max_speed: NotRequired[float]
    occupancy: NotRequired[int]
    payload_capacity: NotRequired[int]
    tire_count: NotRequired[int]
    trailer: NotRequired[RouteTrailerOptionsDict]
    truck_type: NotRequired[TruckTypeOrStr]
    tunnel_restriction_code: NotRequired[str]
    weight_per_axle: NotRequired[int]
    weight_per_axle_group: NotRequired[WeightPerAxleGroupDict]
    width: NotRequired[int]
