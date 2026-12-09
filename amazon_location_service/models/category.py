from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Category(SdkBaseModel):
    id: str = Field(alias="Id")
    """The category ID."""

    name: str = Field(alias="Name")
    """The category name."""

    localized_name: Optional[str] = Field(default=UNSET, alias="LocalizedName")
    """Localized name of the category type."""

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Boolean which indicates if this category is the primary offered by the place."""


class CategoryDict(TypedDict):
    id: str
    name: str
    localized_name: NotRequired[str]
    primary: NotRequired[bool]
