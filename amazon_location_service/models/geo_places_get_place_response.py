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
from .postal_code_details import PostalCodeDetails, PostalCodeDetailsDict
from .related_place import RelatedPlace, RelatedPlaceDict


class GeoPlacesGetPlaceResponse(SdkBaseModel):
    place_id: str = Field(alias="PlaceId")
    """The PlaceId of the place you wish to receive the information for."""

    place_type: PlaceTypeVariantUgwiodOrStr = Field(alias="PlaceType")
    """A PlaceType is a category that the result place must belong to."""

    title: str = Field(alias="Title")
    """The localized display name of this result item based on request parameter language."""

    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the query is charged at. For more information on pricing, please visit Amazon
    Location Service Pricing."""

    address: Optional[Address] = Field(default=UNSET, alias="Address")
    address_number_corrected: Optional[bool] = Field(default=UNSET, alias="AddressNumberCorrected")
    """Boolean indicating if the address provided has been corrected. Not available in ap-southeast-1 and ap-southeast-5
    regions for GrabMaps customers."""

    postal_code_details: Optional[list[PostalCodeDetails]] = Field(default=UNSET, alias="PostalCodeDetails")
    """Contains details about the postal code of the place/result. Not available in ap-southeast-1 and ap-southeast-5
    regions for GrabMaps customers."""

    position: Optional[list[float]] = Field(default=UNSET, alias="Position")
    """The position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    map_view: Optional[list[float]] = Field(default=UNSET, alias="MapView")
    """The bounding box enclosing the geometric shape (area or line) that an individual result covers. The bounding box
    formed is defined as a set of four coordinates: [{westward lng}, {southern lat}, {eastward lng}, {northern lat}]"""

    categories: Optional[list[Category]] = Field(default=UNSET, alias="Categories")
    """Categories of results that results must belong to."""

    food_types: Optional[list[FoodType]] = Field(default=UNSET, alias="FoodTypes")
    """List of food types offered by this result. Not available in ap-southeast-1 and ap-southeast-5 regions for
    GrabMaps customers."""

    business_chains: Optional[list[BusinessChain]] = Field(default=UNSET, alias="BusinessChains")
    """The Business Chains associated with the place."""

    contacts: Optional[Contacts] = Field(default=UNSET, alias="Contacts")
    opening_hours: Optional[list[OpeningHours]] = Field(default=UNSET, alias="OpeningHours")
    """List of opening hours objects. Not available in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
    customers."""

    access_points: Optional[list[AccessPoint]] = Field(default=UNSET, alias="AccessPoints")
    """Position of the access point in World Geodetic System (WGS 84) format: [longitude, latitude]. Not available in
    ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    access_restrictions: Optional[list[AccessRestriction]] = Field(default=UNSET, alias="AccessRestrictions")
    """Indicates known access restrictions on a vehicle access point. The index correlates to an access point and
    indicates if access through this point has some form of restriction. Not available in ap-southeast-1 and
    ap-southeast-5 regions for GrabMaps customers."""

    time_zone: Optional[GeoPlacesTimeZone] = Field(default=UNSET, alias="TimeZone")
    political_view: Optional[str] = Field(default=UNSET, alias="PoliticalView")
    """The alpha-2 or alpha-3 character code for the political view of a country. The political view applies to the
    results of the request to represent unresolved territorial claims through the point of view of the specified
    country. Not available in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    phonemes: Optional[PhonemeDetails] = Field(default=UNSET, alias="Phonemes")
    main_address: Optional[RelatedPlace] = Field(default=UNSET, alias="MainAddress")
    secondary_addresses: Optional[list[RelatedPlace]] = Field(default=UNSET, alias="SecondaryAddresses")
    """All secondary addresses that are associated with a main address. A secondary address is one that includes
    secondary designators, such as a Suite or Unit Number, Building, or Floor information. Not available in
    ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. Coverage for this functionality is available in
    the following countries: AUS, CAN, NZL, USA, PRI."""

    place_attributes: Optional[list[PlaceAttributeOrStr]] = Field(default=UNSET, alias="PlaceAttributes")
    """A list of place attributes for the result, such as whether the business offers drive-through service."""

    estimated_point_address: Optional[bool] = Field(default=UNSET, alias="EstimatedPointAddress")
    """If true, indicates that the coordinates of the position and access points of the point address are estimated."""

    cross_references: Optional[list[CrossReference]] = Field(default=UNSET, alias="CrossReferences")
    """The list of supplier references available for this place. Requires the CrossReferences additional feature to be
    enabled."""


class GeoPlacesGetPlaceResponseDict(TypedDict):
    place_id: str
    place_type: PlaceTypeVariantUgwiodOrStr
    title: str
    pricing_bucket: str
    address: NotRequired[AddressDict]
    address_number_corrected: NotRequired[bool]
    postal_code_details: NotRequired[list[PostalCodeDetailsDict]]
    position: NotRequired[list[float]]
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
    main_address: NotRequired[RelatedPlaceDict]
    secondary_addresses: NotRequired[list[RelatedPlaceDict]]
    place_attributes: NotRequired[list[PlaceAttributeOrStr]]
    estimated_point_address: NotRequired[bool]
    cross_references: NotRequired[list[CrossReferenceDict]]
