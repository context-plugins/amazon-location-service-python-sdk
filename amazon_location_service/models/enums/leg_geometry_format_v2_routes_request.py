from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LegGeometryFormatV2RoutesRequest(str, Enum):
    """Specifies the format of the geometry returned for each leg of the route. You can choose between two different
    geometry encoding formats. FlexiblePolyline: A compact and precise encoding format for the leg geometry. For more
    information on the format, see the GitHub repository for https://github.com/aws-geospatial/polyline. Simple: A less
    compact encoding, which is easier to decode but may be less precise and result in larger payloads."""

    FLEXIBLE_POLYLINE = "FlexiblePolyline"
    SIMPLE = "Simple"

    __str__ = str.__str__


LegGeometryFormatV2RoutesRequestOrStr: TypeAlias = Annotated[
    LegGeometryFormatV2RoutesRequest | str, open_enum_validator(LegGeometryFormatV2RoutesRequest)
]
