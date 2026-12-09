from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_avoidance_area_geometry import RouteAvoidanceAreaGeometry, RouteAvoidanceAreaGeometryDict


class RouteAvoidanceArea(SdkBaseModel):
    except_: Optional[list[RouteAvoidanceAreaGeometry]] = Field(default=UNSET, alias="Except")
    """Exceptions to the provided avoidance geometry, to be included while calculating the route."""

    geometry: RouteAvoidanceAreaGeometry = Field(alias="Geometry")


class RouteAvoidanceAreaDict(TypedDict):
    except_: NotRequired[list[RouteAvoidanceAreaGeometryDict]]
    geometry: RouteAvoidanceAreaGeometryDict
