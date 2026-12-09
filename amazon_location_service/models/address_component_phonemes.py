from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .phoneme_transcription import PhonemeTranscription, PhonemeTranscriptionDict


class AddressComponentPhonemes(SdkBaseModel):
    country: Optional[list[PhonemeTranscription]] = Field(default=UNSET, alias="Country")
    """The alpha-2 or alpha-3 character code for the country that the results will be present in."""

    region: Optional[list[PhonemeTranscription]] = Field(default=UNSET, alias="Region")
    """How to pronounce the region or state results should be to be present in."""

    sub_region: Optional[list[PhonemeTranscription]] = Field(default=UNSET, alias="SubRegion")
    """How to pronounce the sub-region or county for which results should be present in."""

    locality: Optional[list[PhonemeTranscription]] = Field(default=UNSET, alias="Locality")
    """How to pronounce the city or locality results should be present in. Example: Vancouver."""

    district: Optional[list[PhonemeTranscription]] = Field(default=UNSET, alias="District")
    """How to pronounce the district or division of a city results should be present in."""

    sub_district: Optional[list[PhonemeTranscription]] = Field(default=UNSET, alias="SubDistrict")
    """How to pronounce the sub-district or division of a city results should be present in."""

    block: Optional[list[PhonemeTranscription]] = Field(default=UNSET, alias="Block")
    """How to pronounce the name of the block."""

    sub_block: Optional[list[PhonemeTranscription]] = Field(default=UNSET, alias="SubBlock")
    """How to pronounce the name of the sub-block."""

    street: Optional[list[PhonemeTranscription]] = Field(default=UNSET, alias="Street")
    """How to pronounce the name of the street results should be present in."""


class AddressComponentPhonemesDict(TypedDict):
    country: NotRequired[list[PhonemeTranscriptionDict]]
    region: NotRequired[list[PhonemeTranscriptionDict]]
    sub_region: NotRequired[list[PhonemeTranscriptionDict]]
    locality: NotRequired[list[PhonemeTranscriptionDict]]
    district: NotRequired[list[PhonemeTranscriptionDict]]
    sub_district: NotRequired[list[PhonemeTranscriptionDict]]
    block: NotRequired[list[PhonemeTranscriptionDict]]
    sub_block: NotRequired[list[PhonemeTranscriptionDict]]
    street: NotRequired[list[PhonemeTranscriptionDict]]
