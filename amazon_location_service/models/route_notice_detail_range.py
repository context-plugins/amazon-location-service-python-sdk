from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteNoticeDetailRange(SdkBaseModel):
    min: Optional[int] = Field(default=UNSET, alias="Min")
    """Minimum value for the range."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """Maximum value for the range."""


class RouteNoticeDetailRangeDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
