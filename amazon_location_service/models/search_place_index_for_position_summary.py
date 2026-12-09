from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchPlaceIndexForPositionSummary(SdkBaseModel):
    position: list[float] = Field(alias="Position")
    """The position specified in the request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Contains the optional result count limit that is specified in the request. Default value: 50"""

    data_source: str = Field(alias="DataSource")
    """The geospatial data provider attached to the place index resource specified in the request. Values can be one of
    the following: Esri Grab Here For more information about data providers, see Amazon Location Service data
    providers."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """The preferred language used to return results. Matches the language in the request. The value is a valid BCP 47
    language tag, for example, en for English."""


class SearchPlaceIndexForPositionSummaryDict(TypedDict):
    position: list[float]
    max_results: NotRequired[int]
    data_source: str
    language: NotRequired[str]
