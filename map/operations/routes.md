<!-- Generated file — do not edit; regenerated with the SDK. -->

# Routes — operations

Accessor: `client.routes` · Source: `amazon_location_service/apis/routes.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.routes.calculate_routes

- **Route**: `POST /v2/routes`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def calculate_routes(*, key: str | None = None, body: V2RoutesRequest | V2RoutesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `CalculateRoutesResponse`
- **Returns (raw)**: `ApiResult[CalculateRoutesResponse, CalculateRoutesErrorBody]`
- **Error**: `CalculateRoutesErrorBody` — **Case A (typed)**
- **Error arms**: `GeoRoutesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2RoutesRequest` | `amazon_location_service/models/v2_routes_request.py` |
| `V2RoutesRequestDict` | `amazon_location_service/models/v2_routes_request.py` |
| `CalculateRoutesResponse` | `amazon_location_service/models/calculate_routes_response.py` |
| `CalculateRoutesErrorBody` | `amazon_location_service/errors/calculate_routes_error.py` |
| `GeoRoutesValidationException` | `amazon_location_service/models/geo_routes_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.routes.create_route_calculator

- **Route**: `POST /routes/v0/calculators`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_route_calculator(*, body: RoutesV0CalculatorsRequest | RoutesV0CalculatorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateRouteCalculatorResponse`
- **Returns (raw)**: `ApiResult[CreateRouteCalculatorResponse, CreateRouteCalculatorErrorBody]`
- **Error**: `CreateRouteCalculatorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutesV0CalculatorsRequest` | `amazon_location_service/models/routes_v0_calculators_request.py` |
| `RoutesV0CalculatorsRequestDict` | `amazon_location_service/models/routes_v0_calculators_request.py` |
| `CreateRouteCalculatorResponse` | `amazon_location_service/models/create_route_calculator_response.py` |
| `CreateRouteCalculatorErrorBody` | `amazon_location_service/errors/create_route_calculator_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_location_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_location_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.routes.delete_route_calculator

- **Route**: `DELETE /routes/v0/calculators/{CalculatorName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_route_calculator(calculator_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `calculator_name`
- **Params**: `calculator_name` — path `CalculatorName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteRouteCalculatorErrorBody]`
- **Error**: `DeleteRouteCalculatorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRouteCalculatorErrorBody` | `amazon_location_service/errors/delete_route_calculator_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.routes.describe_route_calculator

- **Route**: `GET /routes/v0/calculators/{CalculatorName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_route_calculator(calculator_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `calculator_name`
- **Params**: `calculator_name` — path `CalculatorName`
- **Returns (parsed)**: `DescribeRouteCalculatorResponse`
- **Returns (raw)**: `ApiResult[DescribeRouteCalculatorResponse, DescribeRouteCalculatorErrorBody]`
- **Error**: `DescribeRouteCalculatorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeRouteCalculatorResponse` | `amazon_location_service/models/describe_route_calculator_response.py` |
| `DescribeRouteCalculatorErrorBody` | `amazon_location_service/errors/describe_route_calculator_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.routes.list_route_calculators

- **Route**: `POST /routes/v0/list-calculators`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_route_calculators(*, body: RoutesV0ListCalculatorsRequest | RoutesV0ListCalculatorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListRouteCalculatorsResponse`
- **Returns (raw)**: `ApiResult[ListRouteCalculatorsResponse, ListRouteCalculatorsErrorBody]`
- **Error**: `ListRouteCalculatorsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutesV0ListCalculatorsRequest` | `amazon_location_service/models/routes_v0_list_calculators_request.py` |
| `RoutesV0ListCalculatorsRequestDict` | `amazon_location_service/models/routes_v0_list_calculators_request.py` |
| `ListRouteCalculatorsResponse` | `amazon_location_service/models/list_route_calculators_response.py` |
| `ListRouteCalculatorsErrorBody` | `amazon_location_service/errors/list_route_calculators_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.routes.update_route_calculator

- **Route**: `PATCH /routes/v0/calculators/{CalculatorName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_route_calculator(calculator_name: str, *, body: RoutesV0CalculatorsRequestUpdateRouteCalculator | RoutesV0CalculatorsRequestUpdateRouteCalculatorDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `calculator_name`
- **Params**: `calculator_name` — path `CalculatorName` · `body` — JSON body
- **Returns (parsed)**: `UpdateRouteCalculatorResponse`
- **Returns (raw)**: `ApiResult[UpdateRouteCalculatorResponse, UpdateRouteCalculatorErrorBody]`
- **Error**: `UpdateRouteCalculatorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutesV0CalculatorsRequestUpdateRouteCalculator` | `amazon_location_service/models/routes_v0_calculators_request_update_route_calculator.py` |
| `RoutesV0CalculatorsRequestUpdateRouteCalculatorDict` | `amazon_location_service/models/routes_v0_calculators_request_update_route_calculator.py` |
| `UpdateRouteCalculatorResponse` | `amazon_location_service/models/update_route_calculator_response.py` |
| `UpdateRouteCalculatorErrorBody` | `amazon_location_service/errors/update_route_calculator_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

