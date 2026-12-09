from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.geo_places_validation_exception import GeoPlacesValidationException
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

GetPlaceAmazonLocationServicePlacesApiErrorBody: TypeAlias = (
    GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetPlaceAmazonLocationServicePlacesApiError:
    def map(self, status_code: int, content: bytes) -> GetPlaceAmazonLocationServicePlacesApiErrorBody:
        match status_code:
            case 400:
                return decode_json[GeoPlacesValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


get_place_amazon_location_service_places_api_error_mapper: Final[
    ErrorMapper[GetPlaceAmazonLocationServicePlacesApiErrorBody]
] = _GetPlaceAmazonLocationServicePlacesApiError()
