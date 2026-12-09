from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .route_matrix_avoidance_area_geometry import RouteMatrixAvoidanceAreaGeometry, RouteMatrixAvoidanceAreaGeometryDict


class RouteMatrixAvoidanceArea(SdkBaseModel):
    geometry: RouteMatrixAvoidanceAreaGeometry = Field(alias="Geometry")


class RouteMatrixAvoidanceAreaDict(TypedDict):
    geometry: RouteMatrixAvoidanceAreaGeometryDict
