from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category import Category, CategoryDict
from .opening_hours_components import OpeningHoursComponents, OpeningHoursComponentsDict


class OpeningHours(SdkBaseModel):
    display: Optional[list[str]] = Field(default=UNSET, alias="Display")
    """List of opening hours in the format they are displayed in. This can vary by result and in most cases represents
    how the result uniquely formats their opening hours."""

    open_now: Optional[bool] = Field(default=UNSET, alias="OpenNow")
    """Boolean which indicates if the result/place is currently open."""

    components: Optional[list[OpeningHoursComponents]] = Field(default=UNSET, alias="Components")
    """Components of the opening hours object."""

    categories: Optional[list[Category]] = Field(default=UNSET, alias="Categories")
    """Categories of results that results must belong too."""


class OpeningHoursDict(TypedDict):
    display: NotRequired[list[str]]
    open_now: NotRequired[bool]
    components: NotRequired[list[OpeningHoursComponentsDict]]
    categories: NotRequired[list[CategoryDict]]
