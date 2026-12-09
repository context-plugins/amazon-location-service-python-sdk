from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    """A message with the reason for the service quota exceeded exception error."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
