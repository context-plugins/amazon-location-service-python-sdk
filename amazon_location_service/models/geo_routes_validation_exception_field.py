from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GeoRoutesValidationExceptionField(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the Validation Exception Field."""

    message: str = Field(alias="Message")
    """The error message."""


class GeoRoutesValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
