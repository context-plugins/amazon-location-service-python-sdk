from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.zip_classification_code import ZipClassificationCodeOrStr


class UspsZip(SdkBaseModel):
    zip_classification_code: Optional[ZipClassificationCodeOrStr] = Field(default=UNSET, alias="ZipClassificationCode")
    """The ZIP Classification Code, or in other words what type of postal code is it."""


class UspsZipDict(TypedDict):
    zip_classification_code: NotRequired[ZipClassificationCodeOrStr]
