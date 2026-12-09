from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IsolineGeometryFormat(str, Enum):
    """The format of the returned geometries, matching the format specified in the request. Either FlexiblePolyline for
    compact encoding or Simple for GeoJSON-compatible coordinates. Default value:FlexiblePolyline"""

    FLEXIBLE_POLYLINE = "FlexiblePolyline"
    SIMPLE = "Simple"

    __str__ = str.__str__


IsolineGeometryFormatOrStr: TypeAlias = Annotated[
    IsolineGeometryFormat | str, open_enum_validator(IsolineGeometryFormat)
]
