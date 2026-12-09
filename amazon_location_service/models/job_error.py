from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobError(SdkBaseModel):
    code: str = Field(alias="Code")
    """Error code indicating the type of error that occurred."""

    messages: Optional[list[str]] = Field(default=UNSET, alias="Messages")
    """Error messages providing details about the failure."""


class JobErrorDict(TypedDict):
    code: str
    messages: NotRequired[list[str]]
