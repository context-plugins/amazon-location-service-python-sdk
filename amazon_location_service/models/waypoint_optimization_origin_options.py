from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WaypointOptimizationOriginOptions(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The Origin Id."""


class WaypointOptimizationOriginOptionsDict(TypedDict):
    id: NotRequired[str]
