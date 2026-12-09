from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .positional_accuracy import PositionalAccuracy, PositionalAccuracyDict


class InferredState(SdkBaseModel):
    position: Optional[list[float]] = Field(default=UNSET, alias="Position")
    """The device position inferred by the provided position, IP address, cellular signals, and Wi-Fi- access points."""

    accuracy: Optional[PositionalAccuracy] = Field(default=UNSET, alias="Accuracy")
    deviation_distance: Optional[float] = Field(default=UNSET, alias="DeviationDistance")
    """The distance between the inferred position and the device's self-reported position."""

    proxy_detected: bool = Field(alias="ProxyDetected")
    """Indicates if a proxy was used."""


class InferredStateDict(TypedDict):
    position: NotRequired[list[float]]
    accuracy: NotRequired[PositionalAccuracyDict]
    deviation_distance: NotRequired[float]
    proxy_detected: bool
