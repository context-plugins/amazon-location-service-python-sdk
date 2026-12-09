from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_toll_price_value_range import RouteTollPriceValueRange, RouteTollPriceValueRangeDict


class RouteTollPrice(SdkBaseModel):
    currency: str = Field(alias="Currency")
    """Currency code corresponding to the price. This is the same as Currency specified in the request."""

    estimate: bool = Field(alias="Estimate")
    """If the price is an estimate or an exact value."""

    per_duration: Optional[int] = Field(default=UNSET, alias="PerDuration")
    """Duration for which the price corresponds to. Unit: seconds"""

    range_: bool = Field(alias="Range")
    """If the price is a range or an exact value. If any of the toll fares making up the route is a range, the overall
    price is also a range."""

    range_value: Optional[RouteTollPriceValueRange] = Field(default=UNSET, alias="RangeValue")
    value: float = Field(alias="Value")
    """Exact price, if not a range."""


class RouteTollPriceDict(TypedDict):
    currency: str
    estimate: bool
    per_duration: NotRequired[int]
    range_: bool
    range_value: NotRequired[RouteTollPriceValueRangeDict]
    value: float
