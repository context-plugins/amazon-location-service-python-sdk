from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.geo_routes_validation_exception import GeoRoutesValidationException
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody: TypeAlias = (
    GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _CalculateRouteMatrixAmazonLocationServiceOperationsApiError:
    def map(self, status_code: int, content: bytes) -> CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody:
        match status_code:
            case 400:
                return decode_json[GeoRoutesValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


calculate_route_matrix_amazon_location_service_operations_api_error_mapper: Final[
    ErrorMapper[CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody]
] = _CalculateRouteMatrixAmazonLocationServiceOperationsApiError()
