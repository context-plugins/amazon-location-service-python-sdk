from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FoodType(SdkBaseModel):
    localized_name: str = Field(alias="LocalizedName")
    """Localized name of the food type."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The Food Type Id."""

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Boolean which indicates if this food type is the primary offered by the place. For example, if a location serves
    fast food, but also dessert, he primary would likely be fast food."""


class FoodTypeDict(TypedDict):
    localized_name: str
    id: NotRequired[str]
    primary: NotRequired[bool]
