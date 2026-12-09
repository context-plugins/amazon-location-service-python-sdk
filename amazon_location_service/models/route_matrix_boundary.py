from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_matrix_boundary_geometry import RouteMatrixBoundaryGeometry, RouteMatrixBoundaryGeometryDict


class RouteMatrixBoundary(SdkBaseModel):
    geometry: Optional[RouteMatrixBoundaryGeometry] = Field(default=UNSET, alias="Geometry")
    unbounded: Optional[bool] = Field(default=UNSET, alias="Unbounded")
    """No restrictions in terms of a routing boundary, and is typically used for longer routes."""


class RouteMatrixBoundaryDict(TypedDict):
    geometry: NotRequired[RouteMatrixBoundaryGeometryDict]
    unbounded: NotRequired[bool]
