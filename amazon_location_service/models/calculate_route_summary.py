from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CalculateRouteSummary(SdkBaseModel):
    route_b_box: list[float] = Field(alias="RouteBBox")
    """Specifies a geographical box surrounding a route. Used to zoom into a route when displaying it in a map. For
    example, [min x, min y, max x, max y]. The first 2 bbox parameters describe the lower southwest corner: The first
    bbox position is the X coordinate or longitude of the lower southwest corner. The second bbox position is the Y
    coordinate or latitude of the lower southwest corner. The next 2 bbox parameters describe the upper northeast
    corner: The third bbox position is the X coordinate, or longitude of the upper northeast corner. The fourth bbox
    position is the Y coordinate, or latitude"""

    data_source: str = Field(alias="DataSource")
    """The data provider of traffic and road network data used to calculate the route. Indicates one of the available
    providers: Esri Grab Here For more information about data providers, see Amazon Location Service data providers."""

    distance: float = Field(alias="Distance")
    """The total distance covered by the route. The sum of the distance travelled between every stop on the route. If
    Esri is the data source for the route calculator, the route distance can’t be greater than 400 km. If the route
    exceeds 400 km, the response is a 400 RoutesValidationException error."""

    duration_seconds: float = Field(alias="DurationSeconds")
    """The total travel time for the route measured in seconds. The sum of the travel time between every stop on the
    route."""

    distance_unit: str = Field(alias="DistanceUnit")
    """The unit of measurement for route distances."""


class CalculateRouteSummaryDict(TypedDict):
    route_b_box: list[float]
    data_source: str
    distance: float
    duration_seconds: float
    distance_unit: str
