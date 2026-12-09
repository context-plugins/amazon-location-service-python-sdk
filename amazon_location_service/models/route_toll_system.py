from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteTollSystem(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The toll system name."""


class RouteTollSystemDict(TypedDict):
    name: NotRequired[str]
