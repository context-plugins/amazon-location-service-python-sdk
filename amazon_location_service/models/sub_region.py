from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubRegion(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """Abbreviated code for the county or sub-region. Not available in ap-southeast-1 and ap-southeast-5 regions for
    GrabMaps customers."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name for the county or sub-region."""


class SubRegionDict(TypedDict):
    code: NotRequired[str]
    name: NotRequired[str]
