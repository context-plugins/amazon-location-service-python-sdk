from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .place import Place, PlaceDict


class GetPlaceResponse(SdkBaseModel):
    place: Place = Field(alias="Place")


class GetPlaceResponseDict(TypedDict):
    place: PlaceDict
