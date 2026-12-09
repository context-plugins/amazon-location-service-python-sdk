from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.period import PeriodOrStr


class RouteTollPassValidityPeriod(SdkBaseModel):
    period: PeriodOrStr = Field(alias="Period")
    """Validity period."""

    period_count: Optional[int] = Field(default=UNSET, alias="PeriodCount")
    """Counts for the validity period."""


class RouteTollPassValidityPeriodDict(TypedDict):
    period: PeriodOrStr
    period_count: NotRequired[int]
