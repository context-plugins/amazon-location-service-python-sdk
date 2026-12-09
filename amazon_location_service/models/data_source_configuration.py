from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataSourceConfiguration(SdkBaseModel):
    intended_use: Optional[str] = Field(default=UNSET, alias="IntendedUse")
    """Specifies how the results of an operation will be stored by the caller. Valid values include: SingleUse specifies
    that the results won't be stored. Storage specifies that the result can be cached or stored in a database. Default
    value: SingleUse"""


class DataSourceConfigurationDict(TypedDict):
    intended_use: NotRequired[str]
