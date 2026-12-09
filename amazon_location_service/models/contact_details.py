from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category import Category, CategoryDict


class ContactDetails(SdkBaseModel):
    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The contact's label."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The contact's value."""

    categories: Optional[list[Category]] = Field(default=UNSET, alias="Categories")
    """Categories of results that results must belong too."""


class ContactDetailsDict(TypedDict):
    label: NotRequired[str]
    value: NotRequired[str]
    categories: NotRequired[list[CategoryDict]]
