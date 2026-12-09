from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FilterCircle(SdkBaseModel):
    center: list[float] = Field(alias="Center")
    """The center position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    radius: int = Field(alias="Radius")
    """The radius, in meters, of the FilterCircle. For GrabMaps customers,ap-southeast-1 and ap-southeast-5 regions
    support only up to a maximum value of 300,000."""


class FilterCircleDict(TypedDict):
    center: list[float]
    radius: int
