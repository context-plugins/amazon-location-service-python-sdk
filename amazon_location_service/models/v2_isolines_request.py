from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.isoline_geometry_format_v2_isolines_request import IsolineGeometryFormatV2IsolinesRequestOrStr
from .enums.optimize_isoline_for import OptimizeIsolineForOrStr
from .enums.optimize_routing_for import OptimizeRoutingForOrStr
from .enums.travel_mode_v2_isolines_request import TravelModeV2IsolinesRequestOrStr
from .isoline_allow_options import IsolineAllowOptions, IsolineAllowOptionsDict
from .isoline_avoidance_options import IsolineAvoidanceOptions, IsolineAvoidanceOptionsDict
from .isoline_destination_options import IsolineDestinationOptions, IsolineDestinationOptionsDict
from .isoline_granularity_options import IsolineGranularityOptions, IsolineGranularityOptionsDict
from .isoline_origin_options import IsolineOriginOptions, IsolineOriginOptionsDict
from .isoline_thresholds import IsolineThresholds, IsolineThresholdsDict
from .isoline_traffic_options import IsolineTrafficOptions, IsolineTrafficOptionsDict
from .isoline_travel_mode_options import IsolineTravelModeOptions, IsolineTravelModeOptionsDict


class V2IsolinesRequest(SdkBaseModel):
    allow: Optional[IsolineAllowOptions] = Field(default=UNSET, alias="Allow")
    arrival_time: Optional[str] = Field(default=UNSET, alias="ArrivalTime")
    """Determine areas from which Destination can be reached by this time, taking into account predicted traffic
    conditions and working backward to account for congestion patterns. This attribute cannot be used together with
    DepartureTime or DepartNow. Specified as an ISO-8601 timestamp with timezone offset. Time format:
    YYYY-MM-DDThh:mm:ss.sssZ | YYYY-MM-DDThh:mm:ss.sss+hh:mm Examples: 2020-04-22T17:57:24Z 2020-04-22T17:57:24+02:00"""

    avoid: Optional[IsolineAvoidanceOptions] = Field(default=UNSET, alias="Avoid")
    depart_now: Optional[bool] = Field(default=UNSET, alias="DepartNow")
    """When true, uses the current time as the departure time and takes current traffic conditions into account. This
    attribute cannot be used together with DepartureTime or ArrivalTime."""

    departure_time: Optional[str] = Field(default=UNSET, alias="DepartureTime")
    """Determine areas that can be reached when departing at this time, taking into account predicted traffic
    conditions. This attribute cannot be used together with ArrivalTime or DepartNow. Specified as an ISO-8601 timestamp
    with timezone offset. Time format:YYYY-MM-DDThh:mm:ss.sssZ | YYYY-MM-DDThh:mm:ss.sss+hh:mm Examples:
    2020-04-22T17:57:24Z 2020-04-22T17:57:24+02:00"""

    destination: Optional[list[float]] = Field(default=UNSET, alias="Destination")
    """An optional destination point, specified as [longitude, latitude] coordinates. When provided, the service
    calculates areas from which this destination can be reached within the specified thresholds. This reverses the usual
    isoline calculation to show areas that could reach your location, rather than areas you could reach from your
    location. Either Origin or Destination must be provided."""

    destination_options: Optional[IsolineDestinationOptions] = Field(default=UNSET, alias="DestinationOptions")
    isoline_geometry_format: Optional[IsolineGeometryFormatV2IsolinesRequestOrStr] = Field(
        default=UNSET, alias="IsolineGeometryFormat"
    )
    """The format of the returned IsolineGeometry. Default value:FlexiblePolyline"""

    isoline_granularity: Optional[IsolineGranularityOptions] = Field(default=UNSET, alias="IsolineGranularity")
    optimize_isoline_for: Optional[OptimizeIsolineForOrStr] = Field(default=UNSET, alias="OptimizeIsolineFor")
    """Controls the trade-off between calculation speed and isoline precision. Choose FastCalculation for quicker
    results with less detail, AccurateCalculation for more precise results, or BalancedCalculation for a middle ground.
    Default value: BalancedCalculation"""

    optimize_routing_for: Optional[OptimizeRoutingForOrStr] = Field(default=UNSET, alias="OptimizeRoutingFor")
    """Determines whether routes prioritize shortest travel time (FastestRoute) or shortest physical distance
    (ShortestRoute) when calculating reachable areas. Default value: FastestRoute"""

    origin: Optional[list[float]] = Field(default=UNSET, alias="Origin")
    """The starting point for isoline calculations, specified as [longitude, latitude] coordinates. For example, this
    could be a store location, service center, or any point from which you want to calculate reachable areas. Either
    Origin or Destination must be provided."""

    origin_options: Optional[IsolineOriginOptions] = Field(default=UNSET, alias="OriginOptions")
    thresholds: IsolineThresholds = Field(alias="Thresholds")
    traffic: Optional[IsolineTrafficOptions] = Field(default=UNSET, alias="Traffic")
    travel_mode: Optional[TravelModeV2IsolinesRequestOrStr] = Field(default=UNSET, alias="TravelMode")
    """The mode of transportation to use for calculations. This affects which road types or features can be used,
    estimated speed, and the traffic levels that are applied. Car—Standard passenger vehicle routing using roads
    accessible to cars Pedestrian—Walking routes using pedestrian paths, sidewalks, and crossings Scooter—Light
    two-wheeled vehicle routing using roads and paths accessible to scooters Truck—Commercial truck routing considering
    vehicle dimensions, weight restrictions, and hazardous material regulations The mode Scooter also applies to
    motorcycles; set this to Scooter when calculating i"""

    travel_mode_options: Optional[IsolineTravelModeOptions] = Field(default=UNSET, alias="TravelModeOptions")


class V2IsolinesRequestDict(TypedDict):
    allow: NotRequired[IsolineAllowOptionsDict]
    arrival_time: NotRequired[str]
    avoid: NotRequired[IsolineAvoidanceOptionsDict]
    depart_now: NotRequired[bool]
    departure_time: NotRequired[str]
    destination: NotRequired[list[float]]
    destination_options: NotRequired[IsolineDestinationOptionsDict]
    isoline_geometry_format: NotRequired[IsolineGeometryFormatV2IsolinesRequestOrStr]
    isoline_granularity: NotRequired[IsolineGranularityOptionsDict]
    optimize_isoline_for: NotRequired[OptimizeIsolineForOrStr]
    optimize_routing_for: NotRequired[OptimizeRoutingForOrStr]
    origin: NotRequired[list[float]]
    origin_options: NotRequired[IsolineOriginOptionsDict]
    thresholds: IsolineThresholdsDict
    traffic: NotRequired[IsolineTrafficOptionsDict]
    travel_mode: NotRequired[TravelModeV2IsolinesRequestOrStr]
    travel_mode_options: NotRequired[IsolineTravelModeOptionsDict]
