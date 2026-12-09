from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .isoline_avoidance_area_geometry import IsolineAvoidanceAreaGeometry, IsolineAvoidanceAreaGeometryDict


class IsolineAvoidanceArea(SdkBaseModel):
    except_: Optional[list[IsolineAvoidanceAreaGeometry]] = Field(default=UNSET, alias="Except")
    """Areas within the primary avoidance geometry where travel is allowed. For example, you might want to avoid a
    neighborhood but allow travel on a major road that passes through it."""

    geometry: IsolineAvoidanceAreaGeometry = Field(alias="Geometry")


class IsolineAvoidanceAreaDict(TypedDict):
    except_: NotRequired[list[IsolineAvoidanceAreaGeometryDict]]
    geometry: IsolineAvoidanceAreaGeometryDict
