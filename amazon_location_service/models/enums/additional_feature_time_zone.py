from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalFeatureTimeZone(str, Enum):
    TIME_ZONE = "TimeZone"
    PHONEMES = "Phonemes"
    ACCESS = "Access"
    CONTACT = "Contact"
    CROSS_REFERENCES = "CrossReferences"

    __str__ = str.__str__


AdditionalFeatureTimeZoneOrStr: TypeAlias = Annotated[
    AdditionalFeatureTimeZone | str, open_enum_validator(AdditionalFeatureTimeZone)
]
