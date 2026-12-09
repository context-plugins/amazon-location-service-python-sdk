from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_component_match_scores import AddressComponentMatchScores, AddressComponentMatchScoresDict


class ComponentMatchScores(SdkBaseModel):
    title: Optional[float] = Field(default=UNSET, alias="Title")
    """Indicates the match score of the title in the text query that match the found title."""

    address: Optional[AddressComponentMatchScores] = Field(default=UNSET, alias="Address")


class ComponentMatchScoresDict(TypedDict):
    title: NotRequired[float]
    address: NotRequired[AddressComponentMatchScoresDict]
