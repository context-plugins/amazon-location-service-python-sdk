from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineType(str, Enum):
    """The type of engine powering the vehicle, which may affect route calculation due to road restrictions or vehicle
    characteristics. INTERNAL_COMBUSTION—Standard gasoline or diesel engine. ELECTRIC—Battery electric vehicle.
    PLUGIN_HYBRID—Combination of electric and internal combustion engines with plug-in charging capability."""

    ELECTRIC = "Electric"
    INTERNAL_COMBUSTION = "InternalCombustion"
    PLUGIN_HYBRID = "PluginHybrid"

    __str__ = str.__str__


EngineTypeOrStr: TypeAlias = Annotated[EngineType | str, open_enum_validator(EngineType)]
