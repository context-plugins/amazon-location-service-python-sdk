from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .isoline_car_options import IsolineCarOptions, IsolineCarOptionsDict
from .isoline_scooter_options import IsolineScooterOptions, IsolineScooterOptionsDict
from .isoline_truck_options import IsolineTruckOptions, IsolineTruckOptionsDict


class IsolineTravelModeOptions(SdkBaseModel):
    car: Optional[IsolineCarOptions] = Field(default=UNSET, alias="Car")
    scooter: Optional[IsolineScooterOptions] = Field(default=UNSET, alias="Scooter")
    truck: Optional[IsolineTruckOptions] = Field(default=UNSET, alias="Truck")


class IsolineTravelModeOptionsDict(TypedDict):
    car: NotRequired[IsolineCarOptionsDict]
    scooter: NotRequired[IsolineScooterOptionsDict]
    truck: NotRequired[IsolineTruckOptionsDict]
