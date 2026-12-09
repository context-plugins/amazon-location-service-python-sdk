from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .localized_string import LocalizedString, LocalizedStringDict


class RouteTransitSpan(SdkBaseModel):
    country: Optional[str] = Field(default=UNSET, alias="Country")
    """3 letter Country code corresponding to the Span."""

    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """Distance of the computed span. This feature doesn't split a span, but is always computed on a span split by other
    properties. Unit: meters"""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """Duration of the computed span. This feature doesn't split a span, but is always computed on a span split by other
    properties. Unit: seconds"""

    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Offset in the leg geometry corresponding to the start of this span."""

    names: Optional[list[LocalizedString]] = Field(default=UNSET, alias="Names")
    """Names of the transit span in available languages."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """2-3 letter Region code corresponding to the Span. This is either a province or a state."""


class RouteTransitSpanDict(TypedDict):
    country: NotRequired[str]
    distance: NotRequired[int]
    duration: NotRequired[int]
    geometry_offset: NotRequired[int]
    names: NotRequired[list[LocalizedStringDict]]
    region: NotRequired[str]
