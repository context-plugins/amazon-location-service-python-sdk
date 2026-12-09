from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UpdateGeofenceCollectionResponse(SdkBaseModel):
    collection_name: str = Field(alias="CollectionName")
    """The name of the updated geofence collection."""

    collection_arn: str = Field(alias="CollectionArn")
    """The Amazon Resource Name (ARN) of the updated geofence collection. Used to specify a resource across Amazon Web
    Services. Format example: arn:aws:geo:region:account-id:geofence-collection/ExampleGeofenceCollection"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The time when the geofence collection was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""


class UpdateGeofenceCollectionResponseDict(TypedDict):
    collection_name: str
    collection_arn: str
    update_time: RFC3339DateTime
