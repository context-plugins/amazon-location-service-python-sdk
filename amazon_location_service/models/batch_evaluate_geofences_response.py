from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_evaluate_geofences_error import BatchEvaluateGeofencesError, BatchEvaluateGeofencesErrorDict


class BatchEvaluateGeofencesResponse(SdkBaseModel):
    errors: list[BatchEvaluateGeofencesError] = Field(alias="Errors")
    """Contains error details for each device that failed to evaluate its position against the given geofence
    collection."""


class BatchEvaluateGeofencesResponseDict(TypedDict):
    errors: list[BatchEvaluateGeofencesErrorDict]
