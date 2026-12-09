from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_toll_price_summary import RouteTollPriceSummary, RouteTollPriceSummaryDict


class RouteTollSummary(SdkBaseModel):
    total: Optional[RouteTollPriceSummary] = Field(default=UNSET, alias="Total")


class RouteTollSummaryDict(TypedDict):
    total: NotRequired[RouteTollPriceSummaryDict]
