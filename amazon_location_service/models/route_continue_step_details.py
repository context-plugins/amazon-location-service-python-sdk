from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .localized_string import LocalizedString, LocalizedStringDict


class RouteContinueStepDetails(SdkBaseModel):
    intersection: list[LocalizedString] = Field(alias="Intersection")
    """Name of the intersection, if applicable to the step."""


class RouteContinueStepDetailsDict(TypedDict):
    intersection: list[LocalizedStringDict]
