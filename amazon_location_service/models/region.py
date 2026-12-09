from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Region(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """Abbreviated code for a the state, province or region of the country. Not available in ap-southeast-1 and
    ap-southeast-5 regions for GrabMaps customers. Example: BC."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name for a the state, province, or region of the country. Example: British Columbia."""


class RegionDict(TypedDict):
    code: NotRequired[str]
    name: NotRequired[str]
