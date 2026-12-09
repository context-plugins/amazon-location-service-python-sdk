from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.code import CodeOrStr


class RoadSnapNotice(SdkBaseModel):
    code: CodeOrStr = Field(alias="Code")
    """Code corresponding to the issue."""

    title: str = Field(alias="Title")
    """The notice title."""

    trace_point_indexes: list[int] = Field(alias="TracePointIndexes")
    """TracePoint indices for which the provided notice code corresponds to."""


class RoadSnapNoticeDict(TypedDict):
    code: CodeOrStr
    title: str
    trace_point_indexes: list[int]
