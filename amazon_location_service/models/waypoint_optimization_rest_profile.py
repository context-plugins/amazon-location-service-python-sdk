from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WaypointOptimizationRestProfile(SdkBaseModel):
    profile: str = Field(alias="Profile")
    """Pre defined rest profiles for a driver schedule. The only currently supported profile is EU."""


class WaypointOptimizationRestProfileDict(TypedDict):
    profile: str
