from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .place_geometry import PlaceGeometry, PlaceGeometryDict
from .time_zone import TimeZone, TimeZoneDict


class Place(SdkBaseModel):
    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The full name and address of the point of interest such as a city, region, or country. For example, 123 Any
    Street, Any Town, USA."""

    geometry: PlaceGeometry = Field(alias="Geometry")
    address_number: Optional[str] = Field(default=UNSET, alias="AddressNumber")
    """The numerical portion of an address, such as a building number."""

    street: Optional[str] = Field(default=UNSET, alias="Street")
    """The name for a street or a road to identify a location. For example, Main Street."""

    neighborhood: Optional[str] = Field(default=UNSET, alias="Neighborhood")
    """The name of a community district. For example, Downtown."""

    municipality: Optional[str] = Field(default=UNSET, alias="Municipality")
    """A name for a local area, such as a city or town name. For example, Toronto."""

    sub_region: Optional[str] = Field(default=UNSET, alias="SubRegion")
    """A county, or an area that's part of a larger region. For example, Metro Vancouver."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """A name for an area or geographical division, such as a province or state name. For example, British Columbia."""

    country: Optional[str] = Field(default=UNSET, alias="Country")
    """A country/region specified using ISO 3166 3-digit country/region code. For example, CAN."""

    postal_code: Optional[str] = Field(default=UNSET, alias="PostalCode")
    """A group of numbers and letters in a country-specific format, which accompanies the address for the purpose of
    identifying a location."""

    interpolated: Optional[bool] = Field(default=UNSET, alias="Interpolated")
    """True if the result is interpolated from other known places. False if the Place is a known place. Not returned
    when the partner does not provide the information. For example, returns False for an address location that is found
    in the partner data, but returns True if an address does not exist in the partner data and its location is
    calculated by interpolating between other known addresses."""

    time_zone: Optional[TimeZone] = Field(default=UNSET, alias="TimeZone")
    unit_type: Optional[str] = Field(default=UNSET, alias="UnitType")
    """For addresses with a UnitNumber, the type of unit. For example, Apartment. Returned only for a place index that
    uses Esri as a data provider."""

    unit_number: Optional[str] = Field(default=UNSET, alias="UnitNumber")
    """For addresses with multiple units, the unit identifier. Can include numbers and letters, for example 3B or Unit
    123. Returned only for a place index that uses Esri or Grab as a data provider. Is not returned for
    SearchPlaceIndexForPosition."""

    categories: Optional[list[str]] = Field(default=UNSET, alias="Categories")
    """The Amazon Location categories that describe this Place. For more information about using categories, including a
    list of Amazon Location categories, see Categories and filtering, in the Amazon Location Service developer guide."""

    supplemental_categories: Optional[list[str]] = Field(default=UNSET, alias="SupplementalCategories")
    """Categories from the data provider that describe the Place that are not mapped to any Amazon Location
    categories."""

    sub_municipality: Optional[str] = Field(default=UNSET, alias="SubMunicipality")
    """An area that's part of a larger municipality. For example, Blissville is a submunicipality in the Queen County in
    New York. This property supported by Esri and OpenData. The Esri property is district, and the OpenData property is
    borough."""


class PlaceDict(TypedDict):
    label: NotRequired[str]
    geometry: PlaceGeometryDict
    address_number: NotRequired[str]
    street: NotRequired[str]
    neighborhood: NotRequired[str]
    municipality: NotRequired[str]
    sub_region: NotRequired[str]
    region: NotRequired[str]
    country: NotRequired[str]
    postal_code: NotRequired[str]
    interpolated: NotRequired[bool]
    time_zone: NotRequired[TimeZoneDict]
    unit_type: NotRequired[str]
    unit_number: NotRequired[str]
    categories: NotRequired[list[str]]
    supplemental_categories: NotRequired[list[str]]
    sub_municipality: NotRequired[str]
