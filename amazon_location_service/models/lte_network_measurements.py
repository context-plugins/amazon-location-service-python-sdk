from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LteNetworkMeasurements(SdkBaseModel):
    earfcn: int = Field(alias="Earfcn")
    """E-UTRA (Evolved Universal Terrestrial Radio Access) absolute radio frequency channel number (EARFCN)."""

    cell_id: int = Field(alias="CellId")
    """E-UTRAN Cell Identifier (ECI)."""

    pci: int = Field(alias="Pci")
    """Physical Cell ID (PCI)."""

    rsrp: Optional[int] = Field(default=UNSET, alias="Rsrp")
    """Signal power of the reference signal received, measured in dBm (decibel-milliwatts)."""

    rsrq: Optional[float] = Field(default=UNSET, alias="Rsrq")
    """Signal quality of the reference Signal received, measured in decibels (dB)."""


class LteNetworkMeasurementsDict(TypedDict):
    earfcn: int
    cell_id: int
    pci: int
    rsrp: NotRequired[int]
    rsrq: NotRequired[float]
