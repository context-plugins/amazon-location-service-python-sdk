from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category import Category, CategoryDict


class AccessRestriction(SdkBaseModel):
    restricted: Optional[bool] = Field(default=UNSET, alias="Restricted")
    """The restriction."""

    categories: Optional[list[Category]] = Field(default=UNSET, alias="Categories")
    """Categories of results that results must belong too."""


class AccessRestrictionDict(TypedDict):
    restricted: NotRequired[bool]
    categories: NotRequired[list[CategoryDict]]
