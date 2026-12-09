from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_match_scores import ComponentMatchScores, ComponentMatchScoresDict


class MatchScoreDetails(SdkBaseModel):
    overall: Optional[float] = Field(default=UNSET, alias="Overall")
    """Indicates how well the entire input matches the returned. It is equal to 1 if all input tokens are recognized and
    matched."""

    components: Optional[ComponentMatchScores] = Field(default=UNSET, alias="Components")


class MatchScoreDetailsDict(TypedDict):
    overall: NotRequired[float]
    components: NotRequired[ComponentMatchScoresDict]
