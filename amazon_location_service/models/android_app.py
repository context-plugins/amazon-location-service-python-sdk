from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AndroidApp(SdkBaseModel):
    package: str = Field(alias="Package")
    """Unique package name identifier for an Android app. Example: com.mydomain.appname"""

    certificate_fingerprint: str = Field(alias="CertificateFingerprint")
    """20 byte SHA-1 certificate fingerprint associated with the Android app signing certificate. Example:
    BB:0D:AC:74:D3:21:E1:43:67:71:9B:62:91:AF:A1:66:6E:44:5D:75"""


class AndroidAppDict(TypedDict):
    package: str
    certificate_fingerprint: str
