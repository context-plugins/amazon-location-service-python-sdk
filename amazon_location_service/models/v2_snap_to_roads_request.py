from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.snapped_geometry_format_v2_snap_to_roads_request import SnappedGeometryFormatV2SnapToRoadsRequestOrStr
from .enums.travel_mode_car_pedestrian import TravelModeCarPedestrianOrStr
from .road_snap_trace_point import RoadSnapTracePoint, RoadSnapTracePointDict
from .road_snap_travel_mode_options import RoadSnapTravelModeOptions, RoadSnapTravelModeOptionsDict


class V2SnapToRoadsRequest(SdkBaseModel):
    snapped_geometry_format: Optional[SnappedGeometryFormatV2SnapToRoadsRequestOrStr] = Field(
        default=UNSET, alias="SnappedGeometryFormat"
    )
    """Chooses what the returned SnappedGeometry format should be. Default value: FlexiblePolyline"""

    snap_radius: Optional[int] = Field(default=UNSET, alias="SnapRadius")
    """The radius around the provided tracepoint that is considered for snapping. Unit: meters Default value: 300"""

    trace_points: list[RoadSnapTracePoint] = Field(alias="TracePoints")
    """List of trace points to be snapped onto the road network."""

    travel_mode: Optional[TravelModeCarPedestrianOrStr] = Field(default=UNSET, alias="TravelMode")
    """Specifies the mode of transport when calculating a route. Used in estimating the speed of travel and road
    compatibility. Default value: Car"""

    travel_mode_options: Optional[RoadSnapTravelModeOptions] = Field(default=UNSET, alias="TravelModeOptions")


class V2SnapToRoadsRequestDict(TypedDict):
    snapped_geometry_format: NotRequired[SnappedGeometryFormatV2SnapToRoadsRequestOrStr]
    snap_radius: NotRequired[int]
    trace_points: list[RoadSnapTracePointDict]
    travel_mode: NotRequired[TravelModeCarPedestrianOrStr]
    travel_mode_options: NotRequired[RoadSnapTravelModeOptionsDict]
