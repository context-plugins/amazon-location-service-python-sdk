from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.snapped_geometry_format import SnappedGeometryFormatOrStr
from .road_snap_notice import RoadSnapNotice, RoadSnapNoticeDict
from .road_snap_snapped_geometry import RoadSnapSnappedGeometry, RoadSnapSnappedGeometryDict
from .road_snap_snapped_trace_point import RoadSnapSnappedTracePoint, RoadSnapSnappedTracePointDict


class SnapToRoadsResponse(SdkBaseModel):
    notices: list[RoadSnapNotice] = Field(alias="Notices")
    """Notices are additional information returned that indicate issues that occurred during route calculation."""

    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the query is charged at."""

    snapped_geometry: Optional[RoadSnapSnappedGeometry] = Field(default=UNSET, alias="SnappedGeometry")
    snapped_geometry_format: SnappedGeometryFormatOrStr = Field(alias="SnappedGeometryFormat")
    """Specifies the format of the geometry returned for each leg of the route."""

    snapped_trace_points: list[RoadSnapSnappedTracePoint] = Field(alias="SnappedTracePoints")
    """The trace points snapped onto the road network."""


class SnapToRoadsResponseDict(TypedDict):
    notices: list[RoadSnapNoticeDict]
    pricing_bucket: str
    snapped_geometry: NotRequired[RoadSnapSnappedGeometryDict]
    snapped_geometry_format: SnappedGeometryFormatOrStr
    snapped_trace_points: list[RoadSnapSnappedTracePointDict]
