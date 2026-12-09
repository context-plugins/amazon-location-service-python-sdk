from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GeocodeQueryComponents(SdkBaseModel):
    country: Optional[str] = Field(default=UNSET, alias="Country")
    """The alpha-2 or alpha-3 character code for the country that the results will be present in."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The region or state results should be to be present in. Example: North Rhine-Westphalia."""

    sub_region: Optional[str] = Field(default=UNSET, alias="SubRegion")
    """The sub-region or county for which results should be present in."""

    locality: Optional[str] = Field(default=UNSET, alias="Locality")
    """The city or locality results should be present in. Example: Vancouver."""

    district: Optional[str] = Field(default=UNSET, alias="District")
    """The district or division of a city the results should be present in."""

    street: Optional[str] = Field(default=UNSET, alias="Street")
    """The name of the street results should be present in."""

    address_number: Optional[str] = Field(default=UNSET, alias="AddressNumber")
    """The house number or address results should have."""

    postal_code: Optional[str] = Field(default=UNSET, alias="PostalCode")
    """An alphanumeric string included in a postal address to facilitate mail sorting, such as post code, postcode, or
    ZIP code for which the result should possess."""


class GeocodeQueryComponentsDict(TypedDict):
    country: NotRequired[str]
    region: NotRequired[str]
    sub_region: NotRequired[str]
    locality: NotRequired[str]
    district: NotRequired[str]
    street: NotRequired[str]
    address_number: NotRequired[str]
    postal_code: NotRequired[str]
