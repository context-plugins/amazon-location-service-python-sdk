from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category import Category, CategoryDict


class CrossReference(SdkBaseModel):
    source: str = Field(alias="Source")
    """The name of the third-party data supplier (for example, Yelp or TripAdvisor)."""

    source_place_id: str = Field(alias="SourcePlaceId")
    """The place identifier assigned by the third-party supplier."""

    source_categories: Optional[list[Category]] = Field(default=UNSET, alias="SourceCategories")
    """The list of place category identifiers this supplier reference relates to."""


class CrossReferenceDict(TypedDict):
    source: str
    source_place_id: str
    source_categories: NotRequired[list[CategoryDict]]
