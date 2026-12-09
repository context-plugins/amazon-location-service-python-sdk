from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HazardousCargo(str, Enum):
    COMBUSTIBLE = "Combustible"
    CORROSIVE = "Corrosive"
    EXPLOSIVE = "Explosive"
    FLAMMABLE = "Flammable"
    GAS = "Gas"
    HARMFUL_TO_WATER = "HarmfulToWater"
    ORGANIC = "Organic"
    OTHER = "Other"
    POISON = "Poison"
    POISONOUS_INHALATION = "PoisonousInhalation"
    RADIOACTIVE = "Radioactive"

    __str__ = str.__str__


HazardousCargoOrStr: TypeAlias = Annotated[HazardousCargo | str, open_enum_validator(HazardousCargo)]
