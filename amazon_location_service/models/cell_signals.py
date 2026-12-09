from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lte_cell_details import LteCellDetails, LteCellDetailsDict


class CellSignals(SdkBaseModel):
    lte_cell_details: list[LteCellDetails] = Field(alias="LteCellDetails")
    """Information about the Long-Term Evolution (LTE) network the device is connected to."""


class CellSignalsDict(TypedDict):
    lte_cell_details: list[LteCellDetailsDict]
