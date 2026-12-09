from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UseWithVariantHcmxpy(str, Enum):
    """Strategy that defines when the side of street position should be used. AnyStreet will always use the provided
    position. Default value: DividedStreetOnly"""

    ANY_STREET = "AnyStreet"
    DIVIDED_STREET_ONLY = "DividedStreetOnly"

    __str__ = str.__str__


UseWithVariantHcmxpyOrStr: TypeAlias = Annotated[UseWithVariantHcmxpy | str, open_enum_validator(UseWithVariantHcmxpy)]
