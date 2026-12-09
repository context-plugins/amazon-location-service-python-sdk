from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AppleApp(SdkBaseModel):
    bundle_id: str = Field(alias="BundleId")
    """The unique identifier of the app across all Apple platforms (iOS, macOS, tvOS and watchOS). Example:
    com.mydomain.appname"""


class AppleAppDict(TypedDict):
    bundle_id: str
