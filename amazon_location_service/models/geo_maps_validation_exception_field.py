from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GeoMapsValidationExceptionField(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the resource."""

    message: str = Field(alias="Message")
    """The error message."""


class GeoMapsValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
