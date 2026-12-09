from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_point import AccessPoint, AccessPointDict
from .access_restriction import AccessRestriction, AccessRestrictionDict
from .address import Address, AddressDict
from .business_chain import BusinessChain, BusinessChainDict
from .category import Category, CategoryDict
from .cross_reference import CrossReference, CrossReferenceDict
from .enums.place_attribute import PlaceAttributeOrStr
from .enums.place_type_variant_ugwiod import PlaceTypeVariantUgwiodOrStr
from .food_type import FoodType, FoodTypeDict
from .geo_places_time_zone import GeoPlacesTimeZone, GeoPlacesTimeZoneDict
from .phoneme_details import PhonemeDetails, PhonemeDetailsDict


class SuggestPlaceResult(SdkBaseModel):
    place_id: Optional[str] = Field(default=UNSET, alias="PlaceId")
    """The PlaceId of the place you wish to receive the information for."""

    place_type: Optional[PlaceTypeVariantUgwiodOrStr] = Field(default=UNSET, alias="PlaceType")
    """A PlaceType is a category that the result place must belong to."""

    address: Optional[Address] = Field(default=UNSET, alias="Address")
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
    """List of food types offered by this result. Not available in ap-southeast-1 and ap-southeast-5 regions for
    GrabMaps customers."""

    business_chains: Optional[list[BusinessChain]] = Field(default=UNSET, alias="BusinessChains")
    """The Business Chains associated with the place. Not available in ap-southeast-1 and ap-southeast-5 regions for
    GrabMaps customers."""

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
    place_attributes: Optional[list[PlaceAttributeOrStr]] = Field(default=UNSET, alias="PlaceAttributes")
    """A list of place attributes for the result, such as whether the business offers drive-through service."""

    cross_references: Optional[list[CrossReference]] = Field(default=UNSET, alias="CrossReferences")
    """The list of supplier references available for this place. Requires the CrossReferences additional feature to be
    enabled."""


class SuggestPlaceResultDict(TypedDict):
    place_id: NotRequired[str]
    place_type: NotRequired[PlaceTypeVariantUgwiodOrStr]
    address: NotRequired[AddressDict]
    position: NotRequired[list[float]]
    distance: NotRequired[int]
    map_view: NotRequired[list[float]]
    categories: NotRequired[list[CategoryDict]]
    food_types: NotRequired[list[FoodTypeDict]]
    business_chains: NotRequired[list[BusinessChainDict]]
    access_points: NotRequired[list[AccessPointDict]]
    access_restrictions: NotRequired[list[AccessRestrictionDict]]
    time_zone: NotRequired[GeoPlacesTimeZoneDict]
    political_view: NotRequired[str]
    phonemes: NotRequired[PhonemeDetailsDict]
    place_attributes: NotRequired[list[PlaceAttributeOrStr]]
    cross_references: NotRequired[list[CrossReferenceDict]]
