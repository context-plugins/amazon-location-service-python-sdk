from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.postal_authority import PostalAuthorityOrStr
from .enums.postal_code_type import PostalCodeTypeOrStr
from .usps_zip import UspsZip, UspsZipDict
from .usps_zip_plus4 import UspsZipPlus4, UspsZipPlus4Dict


class PostalCodeDetails(SdkBaseModel):
    postal_code: Optional[str] = Field(default=UNSET, alias="PostalCode")
    """An alphanumeric string included in a postal address to facilitate mail sorting, such as post code, postcode, or
    ZIP code for which the result should possess."""

    postal_authority: Optional[PostalAuthorityOrStr] = Field(default=UNSET, alias="PostalAuthority")
    """The postal authority or entity. This could be a governmental authority, a regulatory authority, or a designated
    postal operator."""

    postal_code_type: Optional[PostalCodeTypeOrStr] = Field(default=UNSET, alias="PostalCodeType")
    """The postal code type."""

    usps_zip: Optional[UspsZip] = Field(default=UNSET, alias="UspsZip")
    usps_zip_plus4: Optional[UspsZipPlus4] = Field(default=UNSET, alias="UspsZipPlus4")


class PostalCodeDetailsDict(TypedDict):
    postal_code: NotRequired[str]
    postal_authority: NotRequired[PostalAuthorityOrStr]
    postal_code_type: NotRequired[PostalCodeTypeOrStr]
    usps_zip: NotRequired[UspsZipDict]
    usps_zip_plus4: NotRequired[UspsZipPlus4Dict]
