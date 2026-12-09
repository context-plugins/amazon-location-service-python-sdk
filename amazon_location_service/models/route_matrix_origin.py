from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_matrix_origin_options import RouteMatrixOriginOptions, RouteMatrixOriginOptionsDict


class RouteMatrixOrigin(SdkBaseModel):
    options: Optional[RouteMatrixOriginOptions] = Field(default=UNSET, alias="Options")
    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""


class RouteMatrixOriginDict(TypedDict):
    options: NotRequired[RouteMatrixOriginOptionsDict]
    position: list[float]
