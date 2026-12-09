from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PoiCategory(str, Enum):
    FOOD_AND_DRINK = "FoodAndDrink"
    ENTERTAINMENT = "Entertainment"
    SIGHTS_AND_MUSEUMS = "SightsAndMuseums"
    TRANSPORTATION = "Transportation"
    ACCOMMODATIONS = "Accommodations"
    LEISURE_AND_OUTDOOR = "LeisureAndOutdoor"
    SHOPPING = "Shopping"
    BUSINESS_AND_SERVICES = "BusinessAndServices"
    FACILITIES_AND_BUILDINGS = "FacilitiesAndBuildings"

    __str__ = str.__str__


PoiCategoryOrStr: TypeAlias = Annotated[PoiCategory | str, open_enum_validator(PoiCategory)]
