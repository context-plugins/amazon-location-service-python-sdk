from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidateAddressActionOptions(SdkBaseModel):
    additional_features: Optional[list[str]] = Field(default=UNSET, alias="AdditionalFeatures")
    """A list of optional additional parameters that can be requested for each result. Values: Position - Return the
    position coordinates of the address if available. CountrySpecificAttributes - Return additional information about
    the address specific to the country of origin."""


class ValidateAddressActionOptionsDict(TypedDict):
    additional_features: NotRequired[list[str]]
