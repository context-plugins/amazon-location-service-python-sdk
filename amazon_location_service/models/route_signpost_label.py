from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .localized_string import LocalizedString, LocalizedStringDict
from .route_number import RouteNumber, RouteNumberDict


class RouteSignpostLabel(SdkBaseModel):
    route_number: Optional[RouteNumber] = Field(default=UNSET, alias="RouteNumber")
    text: Optional[LocalizedString] = Field(default=UNSET, alias="Text")


class RouteSignpostLabelDict(TypedDict):
    route_number: NotRequired[RouteNumberDict]
    text: NotRequired[LocalizedStringDict]
