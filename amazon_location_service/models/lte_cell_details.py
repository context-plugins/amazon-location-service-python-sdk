from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lte_local_id import LteLocalId, LteLocalIdDict
from .lte_network_measurements import LteNetworkMeasurements, LteNetworkMeasurementsDict


class LteCellDetails(SdkBaseModel):
    cell_id: int = Field(alias="CellId")
    """The E-UTRAN Cell Identifier (ECI)."""

    mcc: int = Field(alias="Mcc")
    """The Mobile Country Code (MCC)."""

    mnc: int = Field(alias="Mnc")
    """The Mobile Network Code (MNC)"""

    local_id: Optional[LteLocalId] = Field(default=UNSET, alias="LocalId")
    network_measurements: Optional[list[LteNetworkMeasurements]] = Field(default=UNSET, alias="NetworkMeasurements")
    """The network measurements."""

    timing_advance: Optional[int] = Field(default=UNSET, alias="TimingAdvance")
    """Timing Advance (TA)."""

    nr_capable: Optional[bool] = Field(default=UNSET, alias="NrCapable")
    """Indicates whether the LTE object is capable of supporting NR (new radio)."""

    rsrp: Optional[int] = Field(default=UNSET, alias="Rsrp")
    """Signal power of the reference signal received, measured in decibel-milliwatts (dBm)."""

    rsrq: Optional[float] = Field(default=UNSET, alias="Rsrq")
    """Signal quality of the reference Signal received, measured in decibels (dB)."""

    tac: Optional[int] = Field(default=UNSET, alias="Tac")
    """LTE Tracking Area Code (TAC)."""


class LteCellDetailsDict(TypedDict):
    cell_id: int
    mcc: int
    mnc: int
    local_id: NotRequired[LteLocalIdDict]
    network_measurements: NotRequired[list[LteNetworkMeasurementsDict]]
    timing_advance: NotRequired[int]
    nr_capable: NotRequired[bool]
    rsrp: NotRequired[int]
    rsrq: NotRequired[float]
    tac: NotRequired[int]
