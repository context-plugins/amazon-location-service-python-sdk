from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RouteTollPriceValueRange(SdkBaseModel):
    min: float = Field(alias="Min")
    """Minimum price."""

    max: float = Field(alias="Max")
    """Maximum price."""


class RouteTollPriceValueRangeDict(TypedDict):
    min: float
    max: float
