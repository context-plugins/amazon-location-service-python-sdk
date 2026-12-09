from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .geo_routes_route_matrix_entry import GeoRoutesRouteMatrixEntry, GeoRoutesRouteMatrixEntryDict
from .route_matrix_boundary import RouteMatrixBoundary, RouteMatrixBoundaryDict


class GeoRoutesCalculateRouteMatrixResponse(SdkBaseModel):
    error_count: int = Field(alias="ErrorCount")
    """The count of error results in the route matrix. If this number is 0, all routes were calculated successfully."""

    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the query is charged at."""

    route_matrix: list[list[GeoRoutesRouteMatrixEntry]] = Field(alias="RouteMatrix")
    """The calculated route matrix containing the results for all pairs of Origins to Destination positions. Each row
    corresponds to one entry in Origins. Each entry in the row corresponds to the route from that entry in Origins to an
    entry in Destination positions."""

    routing_boundary: RouteMatrixBoundary = Field(alias="RoutingBoundary")


class GeoRoutesCalculateRouteMatrixResponseDict(TypedDict):
    error_count: int
    pricing_bucket: str
    route_matrix: list[list[GeoRoutesRouteMatrixEntryDict]]
    routing_boundary: RouteMatrixBoundaryDict
