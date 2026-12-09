from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalFeatureAmazonLocationServicePlacesApi(str, Enum):
    TIME_ZONE = "TimeZone"
    PHONEMES = "Phonemes"
    ACCESS = "Access"
    CONTACT = "Contact"
    SECONDARY_ADDRESSES = "SecondaryAddresses"
    CROSS_REFERENCES = "CrossReferences"

    __str__ = str.__str__


AdditionalFeatureAmazonLocationServicePlacesApiOrStr: TypeAlias = Annotated[
    AdditionalFeatureAmazonLocationServicePlacesApi | str,
    open_enum_validator(AdditionalFeatureAmazonLocationServicePlacesApi),
]
