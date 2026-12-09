from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.hazardous_cargo import HazardousCargoOrStr
from .road_snap_trailer_options import RoadSnapTrailerOptions, RoadSnapTrailerOptionsDict


class RoadSnapTruckOptions(SdkBaseModel):
    gross_weight: Optional[int] = Field(default=UNSET, alias="GrossWeight")
    """Gross weight of the vehicle including trailers, and goods at capacity. Unit: kilograms"""

    hazardous_cargos: Optional[list[HazardousCargoOrStr]] = Field(default=UNSET, alias="HazardousCargos")
    """List of Hazardous cargos contained in the vehicle."""

    height: Optional[int] = Field(default=UNSET, alias="Height")
    """Height of the vehicle. Unit: centimeters"""

    length: Optional[int] = Field(default=UNSET, alias="Length")
    """Length of the vehicle. Unit: centimeters"""

    trailer: Optional[RoadSnapTrailerOptions] = Field(default=UNSET, alias="Trailer")
    tunnel_restriction_code: Optional[str] = Field(default=UNSET, alias="TunnelRestrictionCode")
    """The tunnel restriction code. Tunnel categories in this list indicate the restrictions which apply to certain
    tunnels in Great Britain. They relate to the types of dangerous goods that can be transported through them. Tunnel
    Category B Risk Level: Limited risk Restrictions: Few restrictions Tunnel Category C Risk Level: Medium risk
    Restrictions: Some restrictions Tunnel Category D Risk Level: High risk Restrictions: Many restrictions occur Tunnel
    Category E Risk Level: Very high risk Restrictions: Restricted tunnel"""

    width: Optional[int] = Field(default=UNSET, alias="Width")
    """Width of the vehicle in centimeters."""


class RoadSnapTruckOptionsDict(TypedDict):
    gross_weight: NotRequired[int]
    hazardous_cargos: NotRequired[list[HazardousCargoOrStr]]
    height: NotRequired[int]
    length: NotRequired[int]
    trailer: NotRequired[RoadSnapTrailerOptionsDict]
    tunnel_restriction_code: NotRequired[str]
    width: NotRequired[int]
