from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .route_signpost_label import RouteSignpostLabel, RouteSignpostLabelDict


class RouteSignpost(SdkBaseModel):
    labels: list[RouteSignpostLabel] = Field(alias="Labels")
    """Labels present on the sign post."""


class RouteSignpostDict(TypedDict):
    labels: list[RouteSignpostLabelDict]
