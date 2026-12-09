from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededException(SdkBaseModel):
    message: str = Field(alias="Message")
    """A message with the reason for the service quota exceeded exception error."""


class ServiceQuotaExceededExceptionDict(TypedDict):
    message: str
