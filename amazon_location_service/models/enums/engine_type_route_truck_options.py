from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineTypeRouteTruckOptions(str, Enum):
    """Engine type of the vehicle."""

    ELECTRIC = "Electric"
    INTERNAL_COMBUSTION = "InternalCombustion"
    PLUGIN_HYBRID = "PluginHybrid"

    __str__ = str.__str__


EngineTypeRouteTruckOptionsOrStr: TypeAlias = Annotated[
    EngineTypeRouteTruckOptions | str, open_enum_validator(EngineTypeRouteTruckOptions)
]
