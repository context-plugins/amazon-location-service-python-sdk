from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.vehicle_category import VehicleCategoryOrStr
from .route_emission_type import RouteEmissionType, RouteEmissionTypeDict


class RouteTollOptions(SdkBaseModel):
    all_transponders: Optional[bool] = Field(default=UNSET, alias="AllTransponders")
    """Specifies if the user has valid transponder with access to all toll systems. This impacts toll calculation, and
    if true the price with transponders is used."""

    all_vignettes: Optional[bool] = Field(default=UNSET, alias="AllVignettes")
    """Specifies if the user has valid vignettes with access for all toll roads. If a user has a vignette for a toll
    road, then toll cost for that road is omitted since no further payment is necessary."""

    currency: Optional[str] = Field(default=UNSET, alias="Currency")
    """Currency code corresponding to the price. This is the same as Currency specified in the request."""

    emission_type: Optional[RouteEmissionType] = Field(default=UNSET, alias="EmissionType")
    vehicle_category: Optional[VehicleCategoryOrStr] = Field(default=UNSET, alias="VehicleCategory")
    """Vehicle category for toll cost calculation."""


class RouteTollOptionsDict(TypedDict):
    all_transponders: NotRequired[bool]
    all_vignettes: NotRequired[bool]
    currency: NotRequired[str]
    emission_type: NotRequired[RouteEmissionTypeDict]
    vehicle_category: NotRequired[VehicleCategoryOrStr]
