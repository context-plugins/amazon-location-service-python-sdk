from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.engine_type import EngineTypeOrStr
from .isoline_vehicle_license_plate import IsolineVehicleLicensePlate, IsolineVehicleLicensePlateDict


class IsolineScooterOptions(SdkBaseModel):
    engine_type: Optional[EngineTypeOrStr] = Field(default=UNSET, alias="EngineType")
    """The type of engine powering the vehicle, which may affect route calculation due to road restrictions or vehicle
    characteristics. INTERNAL_COMBUSTION—Standard gasoline or diesel engine. ELECTRIC—Battery electric vehicle.
    PLUGIN_HYBRID—Combination of electric and internal combustion engines with plug-in charging capability."""

    license_plate: Optional[IsolineVehicleLicensePlate] = Field(default=UNSET, alias="LicensePlate")
    max_speed: Optional[float] = Field(default=UNSET, alias="MaxSpeed")
    """The maximum speed of the vehicle in kilometers per hour. When specified, routes will not include roads with
    higher speed limits. Valid values range from 3.6 km/h (1 m/s) to 252 km/h (70 m/s). Unit: kilometers per hour"""

    occupancy: Optional[int] = Field(default=UNSET, alias="Occupancy")
    """The number of occupants in the vehicle. This can affect route calculations by enabling the use of high-occupancy
    vehicle (HOV) lanes where minimum occupancy requirements are met. Default value: 1"""


class IsolineScooterOptionsDict(TypedDict):
    engine_type: NotRequired[EngineTypeOrStr]
    license_plate: NotRequired[IsolineVehicleLicensePlateDict]
    max_speed: NotRequired[float]
    occupancy: NotRequired[int]
