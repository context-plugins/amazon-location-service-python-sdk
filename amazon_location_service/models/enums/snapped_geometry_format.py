from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SnappedGeometryFormat(str, Enum):
    """Specifies the format of the geometry returned for each leg of the route."""

    FLEXIBLE_POLYLINE = "FlexiblePolyline"
    SIMPLE = "Simple"

    __str__ = str.__str__


SnappedGeometryFormatOrStr: TypeAlias = Annotated[
    SnappedGeometryFormat | str, open_enum_validator(SnappedGeometryFormat)
]
