from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalFeatureV2SuggestRequest(str, Enum):
    CORE = "Core"
    TIME_ZONE = "TimeZone"
    PHONEMES = "Phonemes"
    ACCESS = "Access"
    CROSS_REFERENCES = "CrossReferences"

    __str__ = str.__str__


AdditionalFeatureV2SuggestRequestOrStr: TypeAlias = Annotated[
    AdditionalFeatureV2SuggestRequest | str, open_enum_validator(AdditionalFeatureV2SuggestRequest)
]
