from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_point import AccessPoint, AccessPointDict
from .address import Address, AddressDict
from .category import Category, CategoryDict
from .enums.place_type_variant_ugwiod import PlaceTypeVariantUgwiodOrStr
from .food_type import FoodType, FoodTypeDict
from .geo_places_time_zone import GeoPlacesTimeZone, GeoPlacesTimeZoneDict
from .intersection import Intersection, IntersectionDict
from .postal_code_details import PostalCodeDetails, PostalCodeDetailsDict
from .related_place import RelatedPlace, RelatedPlaceDict


class ReverseGeocodeResultItem(SdkBaseModel):
    place_id: str = Field(alias="PlaceId")
    """The PlaceId of the place you wish to receive the information for."""

    place_type: PlaceTypeVariantUgwiodOrStr = Field(alias="PlaceType")
    """A PlaceType is a category that the result place must belong to."""

    title: str = Field(alias="Title")
    """The localized display name of this result item based on request parameter language."""

    address: Optional[Address] = Field(default=UNSET, alias="Address")
    address_number_corrected: Optional[bool] = Field(default=UNSET, alias="AddressNumberCorrected")
    """Boolean indicating if the address provided has been corrected. Not available in ap-southeast-1 and ap-southeast-5
    regions for GrabMaps customers."""

    postal_code_details: Optional[list[PostalCodeDetails]] = Field(default=UNSET, alias="PostalCodeDetails")
    """Contains details about the postal code of the place/result. Not available in ap-southeast-1 and ap-southeast-5
    regions for GrabMaps customers."""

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

    access_points: Optional[list[AccessPoint]] = Field(default=UNSET, alias="AccessPoints")
    """Position of the access point in World Geodetic System (WGS 84) format: [longitude, latitude]. Not available in
    ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    time_zone: Optional[GeoPlacesTimeZone] = Field(default=UNSET, alias="TimeZone")
    political_view: Optional[str] = Field(default=UNSET, alias="PoliticalView")
    """The alpha-2 or alpha-3 character code for the political view of a country. The political view applies to the
    results of the request to represent unresolved territorial claims through the point of view of the specified
    country. Not available in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    intersections: Optional[list[Intersection]] = Field(default=UNSET, alias="Intersections")
    """All Intersections that are near the provided address. Not available in ap-southeast-1 and ap-southeast-5 regions
    for GrabMaps customers."""

    main_address: Optional[RelatedPlace] = Field(default=UNSET, alias="MainAddress")
    estimated_point_address: Optional[bool] = Field(default=UNSET, alias="EstimatedPointAddress")
    """If true, indicates that the coordinates of the position and access points of the point address are estimated."""


class ReverseGeocodeResultItemDict(TypedDict):
    place_id: str
    place_type: PlaceTypeVariantUgwiodOrStr
    title: str
    address: NotRequired[AddressDict]
    address_number_corrected: NotRequired[bool]
    postal_code_details: NotRequired[list[PostalCodeDetailsDict]]
    position: NotRequired[list[float]]
    distance: NotRequired[int]
    map_view: NotRequired[list[float]]
    categories: NotRequired[list[CategoryDict]]
    food_types: NotRequired[list[FoodTypeDict]]
    access_points: NotRequired[list[AccessPointDict]]
    time_zone: NotRequired[GeoPlacesTimeZoneDict]
    political_view: NotRequired[str]
    intersections: NotRequired[list[IntersectionDict]]
    main_address: NotRequired[RelatedPlaceDict]
    estimated_point_address: NotRequired[bool]
