from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteTollPaymentSite(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name of the payment site."""

    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""


class RouteTollPaymentSiteDict(TypedDict):
    name: NotRequired[str]
    position: list[float]
