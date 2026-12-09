from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calculate_route_matrix_summary import CalculateRouteMatrixSummary, CalculateRouteMatrixSummaryDict
from .route_matrix_entry import RouteMatrixEntry, RouteMatrixEntryDict


class CalculateRouteMatrixResponse(SdkBaseModel):
    route_matrix: list[list[RouteMatrixEntry]] = Field(alias="RouteMatrix")
    """The calculated route matrix containing the results for all pairs of DeparturePositions to DestinationPositions.
    Each row corresponds to one entry in DeparturePositions. Each entry in the row corresponds to the route from that
    entry in DeparturePositions to an entry in DestinationPositions."""

    snapped_departure_positions: Optional[list[list[float]]] = Field(default=UNSET, alias="SnappedDeparturePositions")
    """For routes calculated using an Esri route calculator resource, departure positions are snapped to the closest
    road. For Esri route calculator resources, this returns the list of departure/origin positions used for calculation
    of the RouteMatrix."""

    snapped_destination_positions: Optional[list[list[float]]] = Field(
        default=UNSET, alias="SnappedDestinationPositions"
    )
    """The list of destination positions for the route matrix used for calculation of the RouteMatrix."""

    summary: CalculateRouteMatrixSummary = Field(alias="Summary")


class CalculateRouteMatrixResponseDict(TypedDict):
    route_matrix: list[list[RouteMatrixEntryDict]]
    snapped_departure_positions: NotRequired[list[list[float]]]
    snapped_destination_positions: NotRequired[list[list[float]]]
    summary: CalculateRouteMatrixSummaryDict
