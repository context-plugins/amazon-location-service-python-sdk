from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RouteMatrixExclusionOptions(SdkBaseModel):
    countries: list[str] = Field(alias="Countries")
    """List of countries to be avoided defined by two-letter or three-letter country codes."""


class RouteMatrixExclusionOptionsDict(TypedDict):
    countries: list[str]
