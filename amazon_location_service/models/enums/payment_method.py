from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentMethod(str, Enum):
    BANK_CARD = "BankCard"
    CASH = "Cash"
    CASH_EXACT = "CashExact"
    CREDIT_CARD = "CreditCard"
    PASS_SUBSCRIPTION = "PassSubscription"
    TRAVEL_CARD = "TravelCard"
    TRANSPONDER = "Transponder"
    VIDEO_TOLL = "VideoToll"

    __str__ = str.__str__


PaymentMethodOrStr: TypeAlias = Annotated[PaymentMethod | str, open_enum_validator(PaymentMethod)]
