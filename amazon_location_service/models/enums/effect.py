from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Effect(str, Enum):
    """The effect of the incident on the transit service."""

    DELAYED = "Delayed"
    DETOURED = "Detoured"
    OTHER = "Other"
    SERVICE_ADDED = "ServiceAdded"
    SERVICE_CANCELLED = "ServiceCancelled"
    SERVICE_MODIFIED = "ServiceModified"
    SERVICE_REDUCED = "ServiceReduced"
    STOP_MOVED = "StopMoved"

    __str__ = str.__str__


EffectOrStr: TypeAlias = Annotated[Effect | str, open_enum_validator(Effect)]
