from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.reason import ReasonOrStr
from .geo_maps_validation_exception_field import GeoMapsValidationExceptionField, GeoMapsValidationExceptionFieldDict


class GeoMapsValidationExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    reason: ReasonOrStr = Field(alias="Reason")
    """The field where the invalid entry was detected."""

    field_list: list[GeoMapsValidationExceptionField] = Field(alias="FieldList")
    """A message with the reason for the validation exception error."""


class GeoMapsValidationExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonOrStr
    field_list: list[GeoMapsValidationExceptionFieldDict]
