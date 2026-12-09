from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreateGeofenceCollectionResponse(SdkBaseModel):
    collection_name: str = Field(alias="CollectionName")
    """The name for the geofence collection."""

    collection_arn: str = Field(alias="CollectionArn")
    """The Amazon Resource Name (ARN) for the geofence collection resource. Used when you need to specify a resource
    across all Amazon Web Services. Format example:
    arn:aws:geo:region:account-id:geofence-collection/ExampleGeofenceCollection"""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the geofence collection was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""


class CreateGeofenceCollectionResponseDict(TypedDict):
    collection_name: str
    collection_arn: str
    create_time: RFC3339DateTime
