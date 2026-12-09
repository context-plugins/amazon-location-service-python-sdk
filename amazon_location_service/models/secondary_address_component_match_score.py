from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecondaryAddressComponentMatchScore(SdkBaseModel):
    number: Optional[float] = Field(default=UNSET, alias="Number")
    """Match score for the secondary address number."""


class SecondaryAddressComponentMatchScoreDict(TypedDict):
    number: NotRequired[float]
