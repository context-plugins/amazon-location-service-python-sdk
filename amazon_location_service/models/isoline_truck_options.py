from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.engine_type import EngineTypeOrStr
from .enums.hazardous_cargo import HazardousCargoOrStr
from .enums.truck_type import TruckTypeOrStr
from .isoline_trailer_options import IsolineTrailerOptions, IsolineTrailerOptionsDict
from .isoline_vehicle_license_plate import IsolineVehicleLicensePlate, IsolineVehicleLicensePlateDict
from .weight_per_axle_group import WeightPerAxleGroup, WeightPerAxleGroupDict


class IsolineTruckOptions(SdkBaseModel):
    axle_count: Optional[int] = Field(default=UNSET, alias="AxleCount")
    """The total number of axles on the vehicle. Required for certain road restrictions and weight limit
    calculations."""

    engine_type: Optional[EngineTypeOrStr] = Field(default=UNSET, alias="EngineType")
    """The type of engine powering the vehicle, which may affect route calculation due to road restrictions or vehicle
    characteristics. INTERNAL_COMBUSTION—Standard gasoline or diesel engine. ELECTRIC—Battery electric vehicle.
    PLUGIN_HYBRID—Combination of electric and internal combustion engines with plug-in charging capability."""

    gross_weight: Optional[int] = Field(default=UNSET, alias="GrossWeight")
    """The gross vehicle weight (the maximum weight a vehicle can safely operate at, as specified by the manufacturer)
    in kilograms. Used to avoid roads with weight restrictions and ensure compliance with maximum allowed vehicle weight
    regulations. Unit: kilograms"""

    hazardous_cargos: Optional[list[HazardousCargoOrStr]] = Field(default=UNSET, alias="HazardousCargos")
    """Types of hazardous materials being transported. This affects which roads and tunnels can be used based on local
    regulations. Combustible—Materials that can burn readily Corrosive—Materials that can destroy or irreversibly damage
    other substances Explosive—Materials that can produce an explosion by chemical reaction Flammable—Materials that can
    easily ignite Gas—Hazardous materials in gaseous form HarmfulToWater—Materials that pose a risk to water sources if
    released Organic—Hazardous organic compounds Other—Hazardous materials not covered by other categories Poison—Toxic
    materials PoisonousInh"""

    height: Optional[int] = Field(default=UNSET, alias="Height")
    """The vehicle height in centimeters. Used to avoid routes with low bridges or other height restrictions. Unit:
    centimeters"""

    height_above_first_axle: Optional[int] = Field(default=UNSET, alias="HeightAboveFirstAxle")
    """The height in centimeters measured from the ground to the highest point above the first axle. Used for specific
    bridge and tunnel clearance restrictions. Unit: centimeters"""

    kpra_length: Optional[int] = Field(default=UNSET, alias="KpraLength")
    """The kingpin to rear axle (KPRA) length in centimeters. Used to determine if the vehicle can safely navigate turns
    and intersections. Unit: centimeters"""

    length: Optional[int] = Field(default=UNSET, alias="Length")
    """The total vehicle length in centimeters. Used to avoid roads with length restrictions and determine if the
    vehicle can safely navigate turns. Unit: centimeters"""

    license_plate: Optional[IsolineVehicleLicensePlate] = Field(default=UNSET, alias="LicensePlate")
    max_speed: Optional[float] = Field(default=UNSET, alias="MaxSpeed")
    """The maximum speed in kilometers per hour at which the vehicle can or is permitted to travel. This affects travel
    time calculations and may result in different reachable areas compared to using default speed limits. Value must be
    between 3.6 and 252 kilometers per hour. Unit: kilometers per hour"""

    occupancy: Optional[int] = Field(default=UNSET, alias="Occupancy")
    """The number of occupants in the vehicle. This can affect route calculations by enabling the use of high-occupancy
    vehicle (HOV) lanes where minimum occupancy requirements are met. Default value: 1"""

    payload_capacity: Optional[int] = Field(default=UNSET, alias="PayloadCapacity")
    """The maximum cargo weight in kilograms that the vehicle (including attached trailers) is rated to carry. Unit:
    kilograms"""

    tire_count: Optional[int] = Field(default=UNSET, alias="TireCount")
    """The total number of tires on the vehicle."""

    trailer: Optional[IsolineTrailerOptions] = Field(default=UNSET, alias="Trailer")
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
    """The heaviest weight per axle in kilograms, regardless of axle type or grouping. Used for roads with axle-weight
    restrictions in regions where regulations don't distinguish between different axle configurations. Unit:
    kilograms"""

    weight_per_axle_group: Optional[WeightPerAxleGroup] = Field(default=UNSET, alias="WeightPerAxleGroup")
    width: Optional[int] = Field(default=UNSET, alias="Width")
    """The vehicle width in centimeters. Used to avoid routes with width restrictions. Unit: centimeters"""


class IsolineTruckOptionsDict(TypedDict):
    axle_count: NotRequired[int]
    engine_type: NotRequired[EngineTypeOrStr]
    gross_weight: NotRequired[int]
    hazardous_cargos: NotRequired[list[HazardousCargoOrStr]]
    height: NotRequired[int]
    height_above_first_axle: NotRequired[int]
    kpra_length: NotRequired[int]
    length: NotRequired[int]
    license_plate: NotRequired[IsolineVehicleLicensePlateDict]
    max_speed: NotRequired[float]
    occupancy: NotRequired[int]
    payload_capacity: NotRequired[int]
    tire_count: NotRequired[int]
    trailer: NotRequired[IsolineTrailerOptionsDict]
    truck_type: NotRequired[TruckTypeOrStr]
    tunnel_restriction_code: NotRequired[str]
    weight_per_axle: NotRequired[int]
    weight_per_axle_group: NotRequired[WeightPerAxleGroupDict]
    width: NotRequired[int]
