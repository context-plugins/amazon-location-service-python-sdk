from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validate_address_action_options import ValidateAddressActionOptions, ValidateAddressActionOptionsDict


class JobActionOptions(SdkBaseModel):
    validate_address: Optional[ValidateAddressActionOptions] = Field(default=UNSET, alias="ValidateAddress")


class JobActionOptionsDict(TypedDict):
    validate_address: NotRequired[ValidateAddressActionOptionsDict]
