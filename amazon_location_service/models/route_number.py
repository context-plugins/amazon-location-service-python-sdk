from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.direction import DirectionOrStr


class RouteNumber(SdkBaseModel):
    direction: Optional[DirectionOrStr] = Field(default=UNSET, alias="Direction")
    """Directional identifier of the route."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """List of languages for instructions corresponding to the route number."""

    value: str = Field(alias="Value")
    """The route number."""


class RouteNumberDict(TypedDict):
    direction: NotRequired[DirectionOrStr]
    language: NotRequired[str]
    value: str
