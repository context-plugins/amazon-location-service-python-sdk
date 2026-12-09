from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SnappedGeometryFormatV2SnapToRoadsRequest(str, Enum):
    """Chooses what the returned SnappedGeometry format should be. Default value: FlexiblePolyline"""

    FLEXIBLE_POLYLINE = "FlexiblePolyline"
    SIMPLE = "Simple"

    __str__ = str.__str__


SnappedGeometryFormatV2SnapToRoadsRequestOrStr: TypeAlias = Annotated[
    SnappedGeometryFormatV2SnapToRoadsRequest | str, open_enum_validator(SnappedGeometryFormatV2SnapToRoadsRequest)
]
