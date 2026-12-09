from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteTransponder(SdkBaseModel):
    system_name: Optional[str] = Field(default=UNSET, alias="SystemName")
    """Names of the toll system collecting the toll."""


class RouteTransponderDict(TypedDict):
    system_name: NotRequired[str]
