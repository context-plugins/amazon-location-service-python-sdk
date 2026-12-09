from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiKeyFilter(SdkBaseModel):
    key_status: Optional[str] = Field(default=UNSET, alias="KeyStatus")
    """Filter on Active or Expired API keys."""


class ApiKeyFilterDict(TypedDict):
    key_status: NotRequired[str]
