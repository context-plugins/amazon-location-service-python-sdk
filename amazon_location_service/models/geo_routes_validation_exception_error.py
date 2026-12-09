from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.reason_variant_asrrtj import ReasonVariantAsrrtjOrStr
from .geo_routes_validation_exception_field import (
    GeoRoutesValidationExceptionField,
    GeoRoutesValidationExceptionFieldDict,
)


class GeoRoutesValidationExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    reason: ReasonVariantAsrrtjOrStr = Field(alias="Reason")
    """A message with the reason for the validation exception error."""

    field_list: list[GeoRoutesValidationExceptionField] = Field(alias="FieldList")
    """The field where the invalid entry was detected."""


class GeoRoutesValidationExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonVariantAsrrtjOrStr
    field_list: list[GeoRoutesValidationExceptionFieldDict]
