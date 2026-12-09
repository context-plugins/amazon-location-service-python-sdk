from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.isoline_geometry_format import IsolineGeometryFormatOrStr
from .isoline import Isoline, IsolineDict


class CalculateIsolinesResponse(SdkBaseModel):
    arrival_time: Optional[str] = Field(default=UNSET, alias="ArrivalTime")
    """Time of arrival at the destination, used for traffic calculations. This attribute is returned only if the
    Destination and ArrivalTime attributes were provided in the request. Time format: YYYY-MM-DDThh:mm:ss.sssZ |
    YYYY-MM-DDThh:mm:ss.sss+hh:mm Examples: 2020-04-22T17:57:24Z 2020-04-22T17:57:24+02:00"""

    departure_time: Optional[str] = Field(default=UNSET, alias="DepartureTime")
    """Time of departure from the origin, used for traffic calculations. This attribute is returned when Origin was
    provided in the request and either a specific departure time was requested (DepartureTime) or DepartNow was set to
    true. Time format: YYYY-MM-DDThh:mm:ss.sssZ | YYYY-MM-DDThh:mm:ss.sss+hh:mm Examples: 2020-04-22T17:57:24Z
    2020-04-22T17:57:24+02:00"""

    isoline_geometry_format: IsolineGeometryFormatOrStr = Field(alias="IsolineGeometryFormat")
    """The format of the returned geometries, matching the format specified in the request. Either FlexiblePolyline for
    compact encoding or Simple for GeoJSON-compatible coordinates. Default value:FlexiblePolyline"""

    isolines: list[Isoline] = Field(alias="Isolines")
    """Reachable areas, or isolines, for each threshold specified in the request."""

    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket applied to this calculation. Different buckets apply based on the travel mode and thresholds
    used."""

    snapped_destination: Optional[list[float]] = Field(default=UNSET, alias="SnappedDestination")
    """The actual point on the road network used for calculations, which may differ from the requested destination if
    Destination was not directly on a road."""

    snapped_origin: Optional[list[float]] = Field(default=UNSET, alias="SnappedOrigin")
    """The actual point on the road network used for calculations, which may differ from the requested origin if Origin
    was not directly on a road."""


class CalculateIsolinesResponseDict(TypedDict):
    arrival_time: NotRequired[str]
    departure_time: NotRequired[str]
    isoline_geometry_format: IsolineGeometryFormatOrStr
    isolines: list[IsolineDict]
    pricing_bucket: str
    snapped_destination: NotRequired[list[float]]
    snapped_origin: NotRequired[list[float]]
