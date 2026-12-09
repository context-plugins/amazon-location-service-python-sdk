from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UseWithAmazonLocationServiceRoutesApi(str, Enum):
    """Strategy that defines when the side of street position should be used. Default value: DividedStreetOnly"""

    ANY_STREET = "AnyStreet"
    DIVIDED_STREET_ONLY = "DividedStreetOnly"

    __str__ = str.__str__


UseWithAmazonLocationServiceRoutesApiOrStr: TypeAlias = Annotated[
    UseWithAmazonLocationServiceRoutesApi | str, open_enum_validator(UseWithAmazonLocationServiceRoutesApi)
]
