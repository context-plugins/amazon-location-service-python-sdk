from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchNearbyFilter(SdkBaseModel):
    bounding_box: Optional[list[float]] = Field(default=UNSET, alias="BoundingBox")
    """The bounding box enclosing the geometric shape (area or line) that an individual result covers. The bounding box
    formed is defined as a set 4 coordinates: [{westward lng}, {southern lat}, {eastward lng}, {northern lat}]"""

    include_countries: Optional[list[str]] = Field(default=UNSET, alias="IncludeCountries")
    """A list of countries that all results must be in. Countries are represented by either their alpha-2 or alpha-3
    character codes."""

    include_categories: Optional[list[str]] = Field(default=UNSET, alias="IncludeCategories")
    """Categories of results that results must belong too."""

    exclude_categories: Optional[list[str]] = Field(default=UNSET, alias="ExcludeCategories")
    """Categories of results that results are excluded from."""

    include_business_chains: Optional[list[str]] = Field(default=UNSET, alias="IncludeBusinessChains")
    """The Business Chains associated with the place."""

    exclude_business_chains: Optional[list[str]] = Field(default=UNSET, alias="ExcludeBusinessChains")
    """The Business Chains associated with the place."""

    include_food_types: Optional[list[str]] = Field(default=UNSET, alias="IncludeFoodTypes")
    """Food types that results are included from."""

    exclude_food_types: Optional[list[str]] = Field(default=UNSET, alias="ExcludeFoodTypes")
    """Food types that results are excluded from."""


class SearchNearbyFilterDict(TypedDict):
    bounding_box: NotRequired[list[float]]
    include_countries: NotRequired[list[str]]
    include_categories: NotRequired[list[str]]
    exclude_categories: NotRequired[list[str]]
    include_business_chains: NotRequired[list[str]]
    exclude_business_chains: NotRequired[list[str]]
    include_food_types: NotRequired[list[str]]
    exclude_food_types: NotRequired[list[str]]
