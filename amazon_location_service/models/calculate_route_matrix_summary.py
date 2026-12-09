from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CalculateRouteMatrixSummary(SdkBaseModel):
    data_source: str = Field(alias="DataSource")
    """The data provider of traffic and road network data used to calculate the routes. Indicates one of the available
    providers: Esri Grab Here For more information about data providers, see Amazon Location Service data providers."""

    route_count: int = Field(alias="RouteCount")
    """The count of cells in the route matrix. Equal to the number of DeparturePositions multiplied by the number of
    DestinationPositions."""

    error_count: int = Field(alias="ErrorCount")
    """The count of error results in the route matrix. If this number is 0, all routes were calculated successfully."""

    distance_unit: str = Field(alias="DistanceUnit")
    """The unit of measurement for route distances."""


class CalculateRouteMatrixSummaryDict(TypedDict):
    data_source: str
    route_count: int
    error_count: int
    distance_unit: str
