from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .android_app import AndroidApp, AndroidAppDict
from .apple_app import AppleApp, AppleAppDict


class ApiKeyRestrictions(SdkBaseModel):
    allow_actions: list[str] = Field(alias="AllowActions")
    """A list of allowed actions that an API key resource grants permissions to perform. You must have at least one
    action for each type of resource. For example, if you have a place resource, you must include at least one place
    action. The following are valid values for the actions. Map actions geo:GetMap* - Allows all actions needed for map
    rendering. geo-maps:GetTile - Allows retrieving map tiles. geo-maps:GetStaticMap - Allows retrieving static map
    images. geo-maps:* - Allows all actions related to map functionalities. Place actions geo:SearchPlaceIndexForText -
    Allows geocoding. geo:SearchPlaceI"""

    allow_resources: list[str] = Field(alias="AllowResources")
    """A list of allowed resource ARNs that a API key bearer can perform actions on. The ARN must be the correct ARN for
    a map, place, or route ARN. You may include wildcards in the resource-id to match multiple resources of the same
    type. The resources must be in the same partition, region, and account-id as the key that is being created. Other
    than wildcards, you must include the full ARN, including the arn, partition, service, region, account-id and
    resource-id delimited by colons (:). No spaces allowed, even with wildcards. For example,
    arn:aws:geo:region:account-id:map/ExampleMap*. For more info"""

    allow_referers: Optional[list[str]] = Field(default=UNSET, alias="AllowReferers")
    r"""An optional list of allowed HTTP referers for which requests must originate from. Requests using this API key
    from other domains will not be allowed. Requirements: Contain only alphanumeric characters (A–Z, a–z, 0–9) or any
    symbols in this list $\-._+!*`(),;/?:@=&amp; May contain a percent (%) if followed by 2 hexadecimal digits (A-F,
    a-f, 0-9); this is used for URL encoding purposes. May contain wildcard characters question mark (?) and asterisk
    (*). Question mark (?) will replace any single character (including hexadecimal digits). Asterisk (*) will replace
    any multiple characters (including"""

    allow_android_apps: Optional[list[AndroidApp]] = Field(default=UNSET, alias="AllowAndroidApps")
    """An optional list of allowed Android applications for which requests must originate from. Requests using this API
    key from other sources will not be allowed."""

    allow_apple_apps: Optional[list[AppleApp]] = Field(default=UNSET, alias="AllowAppleApps")
    """An optional list of allowed Apple applications for which requests must originate from. Requests using this API
    key from other sources will not be allowed."""


class ApiKeyRestrictionsDict(TypedDict):
    allow_actions: list[str]
    allow_resources: list[str]
    allow_referers: NotRequired[list[str]]
    allow_android_apps: NotRequired[list[AndroidAppDict]]
    allow_apple_apps: NotRequired[list[AppleAppDict]]
