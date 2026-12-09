from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IsolineGeometryFormatV2IsolinesRequest(str, Enum):
    """The format of the returned IsolineGeometry. Default value:FlexiblePolyline"""

    FLEXIBLE_POLYLINE = "FlexiblePolyline"
    SIMPLE = "Simple"

    __str__ = str.__str__


IsolineGeometryFormatV2IsolinesRequestOrStr: TypeAlias = Annotated[
    IsolineGeometryFormatV2IsolinesRequest | str, open_enum_validator(IsolineGeometryFormatV2IsolinesRequest)
]
