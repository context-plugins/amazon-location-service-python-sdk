from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UseWith(str, Enum):
    """Controls whether side-of-street matching is applied to any street (AnyStreet) or only to divided roads
    (DividedStreetOnly). This is important when the exact side of the street matters - for example, if a building
    entrance is only accessible from one side of a divided highway, or if a parking lot can only be entered from
    northbound lanes. Without correct side-of-street matching, travel time estimates may be inaccurate because they
    don't account for necessary U-turns or detours to reach the correct side. Default value: DividedStreetOnly"""

    ANY_STREET = "AnyStreet"
    DIVIDED_STREET_ONLY = "DividedStreetOnly"

    __str__ = str.__str__


UseWithOrStr: TypeAlias = Annotated[UseWith | str, open_enum_validator(UseWith)]
