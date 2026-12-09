from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchItemError(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The error code associated with the batch request error."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message with the reason for the batch request error."""


class BatchItemErrorDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
