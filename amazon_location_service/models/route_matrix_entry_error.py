from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteMatrixEntryError(SdkBaseModel):
    code: str = Field(alias="Code")
    """The type of error which occurred for the route calculation."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message about the error that occurred for the route calculation."""


class RouteMatrixEntryErrorDict(TypedDict):
    code: str
    message: NotRequired[str]
