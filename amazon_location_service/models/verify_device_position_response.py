from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .inferred_state import InferredState, InferredStateDict


class VerifyDevicePositionResponse(SdkBaseModel):
    inferred_state: InferredState = Field(alias="InferredState")
    device_id: str = Field(alias="DeviceId")
    """The device identifier."""

    sample_time: RFC3339DateTime = Field(alias="SampleTime")
    """The timestamp at which the device's position was determined. Uses ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    received_time: RFC3339DateTime = Field(alias="ReceivedTime")
    """The timestamp for when the tracker resource received the device position in ISO 8601 format:
    YYYY-MM-DDThh:mm:ss.sssZ."""

    distance_unit: str = Field(alias="DistanceUnit")
    """The distance unit for the verification response."""


class VerifyDevicePositionResponseDict(TypedDict):
    inferred_state: InferredStateDict
    device_id: str
    sample_time: RFC3339DateTime
    received_time: RFC3339DateTime
    distance_unit: str
