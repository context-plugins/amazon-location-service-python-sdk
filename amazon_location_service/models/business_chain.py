from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BusinessChain(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The business chain name."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The Business Chain Id."""


class BusinessChainDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
