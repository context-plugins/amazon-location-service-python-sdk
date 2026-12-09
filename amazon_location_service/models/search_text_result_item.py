from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_point import AccessPoint, AccessPointDict
from .access_restriction import AccessRestriction, AccessRestrictionDict
from .address import Address, AddressDict
from .business_chain import BusinessChain, BusinessChainDict
from .category import Category, CategoryDict
from .contacts import Contacts, ContactsDict
from .cross_reference import CrossReference, CrossReferenceDict
from .enums.place_attribute import PlaceAttributeOrStr
from .enums.place_type_variant_ugwiod import PlaceTypeVariantUgwiodOrStr
from .food_type import FoodType, FoodTypeDict
from .geo_places_time_zone import GeoPlacesTimeZone, GeoPlacesTimeZoneDict
from .opening_hours import OpeningHours, OpeningHoursDict
from .phoneme_details import PhonemeDetails, PhonemeDetailsDict


class SearchTextResultItem(SdkBaseModel):
    place_id: str = Field(alias="PlaceId")
    """The PlaceId of the place you wish to receive the information for."""

    place_type: PlaceTypeVariantUgwiodOrStr = Field(alias="PlaceType")
    """A PlaceType is a category that the result place must belong to."""

    title: str = Field(alias="Title")
    """The item's title."""

    address: Optional[Address] = Field(default=UNSET, alias="Address")
    address_number_corrected: Optional[bool] = Field(default=UNSET, alias="AddressNumberCorrected")
    """Boolean indicating if the address provided has been corrected."""

    position: Optional[list[float]] = Field(default=UNSET, alias="Position")
    """The position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """The distance in meters from the QueryPosition."""

    map_view: Optional[list[float]] = Field(default=UNSET, alias="MapView")
    """The bounding box enclosing the geometric shape (area or line) that an individual result covers. The bounding box
    formed is defined as a set 4 coordinates: [{westward lng}, {southern lat}, {eastward lng}, {northern lat}]"""

    categories: Optional[list[Category]] = Field(default=UNSET, alias="Categories")
    """Categories of results that results must belong to."""

    food_types: Optional[list[FoodType]] = Field(default=UNSET, alias="FoodTypes")
    """List of food types offered by this result."""

    business_chains: Optional[list[BusinessChain]] = Field(default=UNSET, alias="BusinessChains")
    """The Business Chains associated with the place."""

    contacts: Optional[Contacts] = Field(default=UNSET, alias="Contacts")
    opening_hours: Optional[list[OpeningHours]] = Field(default=UNSET, alias="OpeningHours")
    """List of opening hours objects. Not available in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
    customers."""

    access_points: Optional[list[AccessPoint]] = Field(default=UNSET, alias="AccessPoints")
    """Position of the access point in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    access_restrictions: Optional[list[AccessRestriction]] = Field(default=UNSET, alias="AccessRestrictions")
    """Indicates known access restrictions on a vehicle access point. The index correlates to an access point and
    indicates if access through this point has some form of restriction."""

    time_zone: Optional[GeoPlacesTimeZone] = Field(default=UNSET, alias="TimeZone")
    political_view: Optional[str] = Field(default=UNSET, alias="PoliticalView")
    """The alpha-2 or alpha-3 character code for the political view of a country. The political view applies to the
    results of the request to represent unresolved territorial claims through the point of view of the specified
    country."""

    phonemes: Optional[PhonemeDetails] = Field(default=UNSET, alias="Phonemes")
    place_attributes: Optional[list[PlaceAttributeOrStr]] = Field(default=UNSET, alias="PlaceAttributes")
    """A list of place attributes for the result, such as whether the business offers drive-through service."""

    cross_references: Optional[list[CrossReference]] = Field(default=UNSET, alias="CrossReferences")
    """The list of supplier references available for this place. Requires the CrossReferences additional feature to be
    enabled."""


class SearchTextResultItemDict(TypedDict):
    place_id: str
    place_type: PlaceTypeVariantUgwiodOrStr
    title: str
    address: NotRequired[AddressDict]
    address_number_corrected: NotRequired[bool]
    position: NotRequired[list[float]]
    distance: NotRequired[int]
    map_view: NotRequired[list[float]]
    categories: NotRequired[list[CategoryDict]]
    food_types: NotRequired[list[FoodTypeDict]]
    business_chains: NotRequired[list[BusinessChainDict]]
    contacts: NotRequired[ContactsDict]
    opening_hours: NotRequired[list[OpeningHoursDict]]
    access_points: NotRequired[list[AccessPointDict]]
    access_restrictions: NotRequired[list[AccessRestrictionDict]]
    time_zone: NotRequired[GeoPlacesTimeZoneDict]
    political_view: NotRequired[str]
    phonemes: NotRequired[PhonemeDetailsDict]
    place_attributes: NotRequired[list[PlaceAttributeOrStr]]
    cross_references: NotRequired[list[CrossReferenceDict]]
