from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    reason: str = Field(alias="Reason")
    """A message with the reason for the validation exception error."""

    field_list: list[ValidationExceptionField] = Field(alias="FieldList")
    """The field where the invalid entry was detected."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: str
    field_list: list[ValidationExceptionFieldDict]
