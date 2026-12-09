from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_matrix_matching_options import RouteMatrixMatchingOptions, RouteMatrixMatchingOptionsDict
from .route_matrix_side_of_street_options import RouteMatrixSideOfStreetOptions, RouteMatrixSideOfStreetOptionsDict


class RouteMatrixDestinationOptions(SdkBaseModel):
    avoid_actions_for_distance: Optional[int] = Field(default=UNSET, alias="AvoidActionsForDistance")
    """Avoids actions for the provided distance. This is typically to consider for users in moving vehicles who may not
    have sufficient time to make an action at an origin or a destination."""

    heading: Optional[float] = Field(default=UNSET, alias="Heading")
    """GPS Heading at the position."""

    matching: Optional[RouteMatrixMatchingOptions] = Field(default=UNSET, alias="Matching")
    side_of_street: Optional[RouteMatrixSideOfStreetOptions] = Field(default=UNSET, alias="SideOfStreet")


class RouteMatrixDestinationOptionsDict(TypedDict):
    avoid_actions_for_distance: NotRequired[int]
    heading: NotRequired[float]
    matching: NotRequired[RouteMatrixMatchingOptionsDict]
    side_of_street: NotRequired[RouteMatrixSideOfStreetOptionsDict]
