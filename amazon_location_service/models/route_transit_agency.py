from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteTransitAgency(SdkBaseModel):
    name: str = Field(alias="Name")
    """Name of the agency."""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """URL to the agency's website."""


class RouteTransitAgencyDict(TypedDict):
    name: str
    url: NotRequired[str]
