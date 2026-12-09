from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of access point, indicating its intended use. Only applies to results of type place."""

    DELIVERY = "Delivery"
    EMERGENCY = "Emergency"
    ENTRANCE = "Entrance"
    LOADING = "Loading"
    OTHER = "Other"
    PARKING = "Parking"
    TAXI = "Taxi"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
