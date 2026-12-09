from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.reason_variant_hwloux import ReasonVariantHwlouxOrStr
from .geo_places_validation_exception_field import (
    GeoPlacesValidationExceptionField,
    GeoPlacesValidationExceptionFieldDict,
)


class GeoPlacesValidationExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    reason: ReasonVariantHwlouxOrStr = Field(alias="Reason")
    """Test stub for reason"""

    field_list: list[GeoPlacesValidationExceptionField] = Field(alias="FieldList")
    """Test stub for FieldList."""


class GeoPlacesValidationExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonVariantHwlouxOrStr
    field_list: list[GeoPlacesValidationExceptionFieldDict]
