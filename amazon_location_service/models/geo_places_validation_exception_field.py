from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GeoPlacesValidationExceptionField(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the resource."""

    message: str = Field(alias="Message")
    """The error message."""


class GeoPlacesValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
