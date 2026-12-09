from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceType(str, Enum):
    """Device type for which the link is intended."""

    ANDROID = "Android"
    IOS = "Ios"
    WEB = "Web"

    __str__ = str.__str__


DeviceTypeOrStr: TypeAlias = Annotated[DeviceType | str, open_enum_validator(DeviceType)]
