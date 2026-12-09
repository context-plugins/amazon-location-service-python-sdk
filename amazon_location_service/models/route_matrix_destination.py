from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_matrix_destination_options import RouteMatrixDestinationOptions, RouteMatrixDestinationOptionsDict


class RouteMatrixDestination(SdkBaseModel):
    options: Optional[RouteMatrixDestinationOptions] = Field(default=UNSET, alias="Options")
    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""


class RouteMatrixDestinationDict(TypedDict):
    options: NotRequired[RouteMatrixDestinationOptionsDict]
    position: list[float]
