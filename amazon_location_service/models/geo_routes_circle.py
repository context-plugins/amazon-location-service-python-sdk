from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GeoRoutesCircle(SdkBaseModel):
    center: list[float] = Field(alias="Center")
    """Center of the Circle in World Geodetic System (WGS 84) format: [longitude, latitude]. Example: [-123.1174,
    49.2847] represents the position with longitude -123.1174 and latitude 49.2847."""

    radius: float = Field(alias="Radius")
    """Radius of the Circle. Unit: meters Valid Range: Minimum value of 0. Maximum value of 200000."""


class GeoRoutesCircleDict(TypedDict):
    center: list[float]
    radius: float
