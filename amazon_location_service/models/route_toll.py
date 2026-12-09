from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_toll_payment_site import RouteTollPaymentSite, RouteTollPaymentSiteDict
from .route_toll_rate import RouteTollRate, RouteTollRateDict


class RouteToll(SdkBaseModel):
    country: Optional[str] = Field(default=UNSET, alias="Country")
    """The alpha-2 or alpha-3 character code for the country."""

    payment_sites: list[RouteTollPaymentSite] = Field(alias="PaymentSites")
    """Locations or sites where the toll fare is collected."""

    rates: list[RouteTollRate] = Field(alias="Rates")
    """Toll rates that need to be paid to travel this leg of the route."""

    systems: list[int] = Field(alias="Systems")
    """Toll systems are authorities that collect payments for the toll."""


class RouteTollDict(TypedDict):
    country: NotRequired[str]
    payment_sites: list[RouteTollPaymentSiteDict]
    rates: list[RouteTollRateDict]
    systems: list[int]
