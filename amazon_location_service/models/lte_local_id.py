from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LteLocalId(SdkBaseModel):
    earfcn: int = Field(alias="Earfcn")
    """E-UTRA (Evolved Universal Terrestrial Radio Access) absolute radio frequency channel number (EARFCN)."""

    pci: int = Field(alias="Pci")
    """Physical Cell ID (PCI)."""


class LteLocalIdDict(TypedDict):
    earfcn: int
    pci: int
