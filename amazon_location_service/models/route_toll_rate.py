from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payment_method import PaymentMethodOrStr
from .route_toll_pass import RouteTollPass, RouteTollPassDict
from .route_toll_price import RouteTollPrice, RouteTollPriceDict
from .route_transponder import RouteTransponder, RouteTransponderDict


class RouteTollRate(SdkBaseModel):
    applicable_times: Optional[str] = Field(default=UNSET, alias="ApplicableTimes")
    """Time when the rate is valid."""

    converted_price: Optional[RouteTollPrice] = Field(default=UNSET, alias="ConvertedPrice")
    id: str = Field(alias="Id")
    """The Toll rate Id."""

    local_price: RouteTollPrice = Field(alias="LocalPrice")
    name: str = Field(alias="Name")
    """The name of the toll."""

    pass_: Optional[RouteTollPass] = Field(default=UNSET, alias="Pass")
    payment_methods: list[PaymentMethodOrStr] = Field(alias="PaymentMethods")
    """Accepted payment methods at the toll."""

    transponders: list[RouteTransponder] = Field(alias="Transponders")
    """Transponders for which this toll can be applied."""


class RouteTollRateDict(TypedDict):
    applicable_times: NotRequired[str]
    converted_price: NotRequired[RouteTollPriceDict]
    id: str
    local_price: RouteTollPriceDict
    name: str
    pass_: NotRequired[RouteTollPassDict]
    payment_methods: list[PaymentMethodOrStr]
    transponders: list[RouteTransponderDict]
