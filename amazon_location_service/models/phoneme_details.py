from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_component_phonemes import AddressComponentPhonemes, AddressComponentPhonemesDict
from .phoneme_transcription import PhonemeTranscription, PhonemeTranscriptionDict


class PhonemeDetails(SdkBaseModel):
    title: Optional[list[PhonemeTranscription]] = Field(default=UNSET, alias="Title")
    """List of PhonemeTranscription. See PhonemeTranscription for fields."""

    address: Optional[AddressComponentPhonemes] = Field(default=UNSET, alias="Address")


class PhonemeDetailsDict(TypedDict):
    title: NotRequired[list[PhonemeTranscriptionDict]]
    address: NotRequired[AddressComponentPhonemesDict]
