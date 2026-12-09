from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_toll_pass_validity_period import RouteTollPassValidityPeriod, RouteTollPassValidityPeriodDict


class RouteTollPass(SdkBaseModel):
    includes_return_trip: Optional[bool] = Field(default=UNSET, alias="IncludesReturnTrip")
    """If the pass includes the rate for the return leg of the trip."""

    senior_pass: Optional[bool] = Field(default=UNSET, alias="SeniorPass")
    """If the pass is only valid for senior persons."""

    transfer_count: Optional[int] = Field(default=UNSET, alias="TransferCount")
    """If the toll pass can be transferred, and how many times."""

    trip_count: Optional[int] = Field(default=UNSET, alias="TripCount")
    """Number of trips the pass is valid for."""

    validity_period: Optional[RouteTollPassValidityPeriod] = Field(default=UNSET, alias="ValidityPeriod")


class RouteTollPassDict(TypedDict):
    includes_return_trip: NotRequired[bool]
    senior_pass: NotRequired[bool]
    transfer_count: NotRequired[int]
    trip_count: NotRequired[int]
    validity_period: NotRequired[RouteTollPassValidityPeriodDict]
