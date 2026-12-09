from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_placement import TypePlacementOrStr


class StreetComponents(SdkBaseModel):
    base_name: Optional[str] = Field(default=UNSET, alias="BaseName")
    """Base name part of the street name. Example: Younge from the "Younge street"."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """Street type part of the street name. Example: "avenue"."""

    type_placement: Optional[TypePlacementOrStr] = Field(default=UNSET, alias="TypePlacement")
    """Defines if the street type is before or after the base name."""

    type_separator: Optional[str] = Field(default=UNSET, alias="TypeSeparator")
    """Defines a separator character such as "" or " " between the base name and type."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """A prefix is a directional identifier that precedes, but is not included in, the base name of a road. Example: E
    for East."""

    suffix: Optional[str] = Field(default=UNSET, alias="Suffix")
    """A suffix is a directional identifier that follows, but is not included in, the base name of a road. Example W for
    West."""

    direction: Optional[str] = Field(default=UNSET, alias="Direction")
    """Indicates the official directional identifiers assigned to highways."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """A BCP 47 compliant language codes for the results to be rendered in. If there is no data for the result in the
    requested language, data will be returned in the default language for the entry."""


class StreetComponentsDict(TypedDict):
    base_name: NotRequired[str]
    type_: NotRequired[str]
    type_placement: NotRequired[TypePlacementOrStr]
    type_separator: NotRequired[str]
    prefix: NotRequired[str]
    suffix: NotRequired[str]
    direction: NotRequired[str]
    language: NotRequired[str]
