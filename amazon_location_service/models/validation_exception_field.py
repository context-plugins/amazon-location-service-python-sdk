from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str = Field(alias="Name")
    """The field name where the invalid entry was detected."""

    message: str = Field(alias="Message")
    """A message with the reason for the validation exception error."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
