from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .admin_names import AdminNames, AdminNamesDict


class TranslationDetails(SdkBaseModel):
    locality: Optional[list[AdminNames]] = Field(default=UNSET, alias="Locality")
    """A list of administrative names and translations for the locality address component."""

    region: Optional[list[AdminNames]] = Field(default=UNSET, alias="Region")
    """A list of administrative names and translations for the region address component."""

    district: Optional[list[AdminNames]] = Field(default=UNSET, alias="District")
    """A list of administrative names and translations for the district address component."""

    sub_region: Optional[list[AdminNames]] = Field(default=UNSET, alias="SubRegion")
    """A list of administrative names and translations for the sub-region address component."""


class TranslationDetailsDict(TypedDict):
    locality: NotRequired[list[AdminNamesDict]]
    region: NotRequired[list[AdminNamesDict]]
    district: NotRequired[list[AdminNamesDict]]
    sub_region: NotRequired[list[AdminNamesDict]]
