<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_location_service/apis/operations.py` · 36 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.associate_tracker_consumer

- **Route**: `POST /tracking/v0/trackers/{TrackerName}/consumers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_tracker_consumer(tracker_name: str, *, body: TrackingV0TrackersConsumersRequest | TrackingV0TrackersConsumersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateTrackerConsumerErrorBody]`
- **Error**: `AssociateTrackerConsumerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersConsumersRequest` | `amazon_location_service/models/tracking_v0_trackers_consumers_request.py` |
| `TrackingV0TrackersConsumersRequestDict` | `amazon_location_service/models/tracking_v0_trackers_consumers_request.py` |
| `AssociateTrackerConsumerErrorBody` | `amazon_location_service/errors/associate_tracker_consumer_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_location_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_location_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.autocomplete

- **Route**: `POST /v2/autocomplete`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def autocomplete(*, key: str | None = None, body: V2AutocompleteRequest | V2AutocompleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `AutocompleteResponse`
- **Returns (raw)**: `ApiResult[AutocompleteResponse, AutocompleteErrorBody]`
- **Error**: `AutocompleteErrorBody` — **Case A (typed)**
- **Error arms**: `GeoPlacesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2AutocompleteRequest` | `amazon_location_service/models/v2_autocomplete_request.py` |
| `V2AutocompleteRequestDict` | `amazon_location_service/models/v2_autocomplete_request.py` |
| `AutocompleteResponse` | `amazon_location_service/models/autocomplete_response.py` |
| `AutocompleteErrorBody` | `amazon_location_service/errors/autocomplete_error.py` |
| `GeoPlacesValidationException` | `amazon_location_service/models/geo_places_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.batch_delete_device_position_history

- **Route**: `POST /tracking/v0/trackers/{TrackerName}/delete-positions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_delete_device_position_history(tracker_name: str, *, body: TrackingV0TrackersDeletePositionsRequest | TrackingV0TrackersDeletePositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName` · `body` — JSON body
- **Returns (parsed)**: `BatchDeleteDevicePositionHistoryResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteDevicePositionHistoryResponse, BatchDeleteDevicePositionHistoryErrorBody]`
- **Error**: `BatchDeleteDevicePositionHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersDeletePositionsRequest` | `amazon_location_service/models/tracking_v0_trackers_delete_positions_request.py` |
| `TrackingV0TrackersDeletePositionsRequestDict` | `amazon_location_service/models/tracking_v0_trackers_delete_positions_request.py` |
| `BatchDeleteDevicePositionHistoryResponse` | `amazon_location_service/models/batch_delete_device_position_history_response.py` |
| `BatchDeleteDevicePositionHistoryErrorBody` | `amazon_location_service/errors/batch_delete_device_position_history_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.batch_delete_geofence

- **Route**: `POST /geofencing/v0/collections/{CollectionName}/delete-geofences`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_delete_geofence(collection_name: str, *, body: GeofencingV0CollectionsDeleteGeofencesRequest | GeofencingV0CollectionsDeleteGeofencesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collection_name`
- **Params**: `collection_name` — path `CollectionName` · `body` — JSON body
- **Returns (parsed)**: `BatchDeleteGeofenceResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteGeofenceResponse, BatchDeleteGeofenceErrorBody]`
- **Error**: `BatchDeleteGeofenceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeofencingV0CollectionsDeleteGeofencesRequest` | `amazon_location_service/models/geofencing_v0_collections_delete_geofences_request.py` |
| `GeofencingV0CollectionsDeleteGeofencesRequestDict` | `amazon_location_service/models/geofencing_v0_collections_delete_geofences_request.py` |
| `BatchDeleteGeofenceResponse` | `amazon_location_service/models/batch_delete_geofence_response.py` |
| `BatchDeleteGeofenceErrorBody` | `amazon_location_service/errors/batch_delete_geofence_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.batch_get_device_position

- **Route**: `POST /tracking/v0/trackers/{TrackerName}/get-positions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_device_position(tracker_name: str, *, body: TrackingV0TrackersGetPositionsRequest | TrackingV0TrackersGetPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName` · `body` — JSON body
- **Returns (parsed)**: `BatchGetDevicePositionResponse`
- **Returns (raw)**: `ApiResult[BatchGetDevicePositionResponse, BatchGetDevicePositionErrorBody]`
- **Error**: `BatchGetDevicePositionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersGetPositionsRequest` | `amazon_location_service/models/tracking_v0_trackers_get_positions_request.py` |
| `TrackingV0TrackersGetPositionsRequestDict` | `amazon_location_service/models/tracking_v0_trackers_get_positions_request.py` |
| `BatchGetDevicePositionResponse` | `amazon_location_service/models/batch_get_device_position_response.py` |
| `BatchGetDevicePositionErrorBody` | `amazon_location_service/errors/batch_get_device_position_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.batch_put_geofence

- **Route**: `POST /geofencing/v0/collections/{CollectionName}/put-geofences`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_put_geofence(collection_name: str, *, body: GeofencingV0CollectionsPutGeofencesRequest | GeofencingV0CollectionsPutGeofencesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collection_name`
- **Params**: `collection_name` — path `CollectionName` · `body` — JSON body
- **Returns (parsed)**: `BatchPutGeofenceResponse`
- **Returns (raw)**: `ApiResult[BatchPutGeofenceResponse, BatchPutGeofenceErrorBody]`
- **Error**: `BatchPutGeofenceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeofencingV0CollectionsPutGeofencesRequest` | `amazon_location_service/models/geofencing_v0_collections_put_geofences_request.py` |
| `GeofencingV0CollectionsPutGeofencesRequestDict` | `amazon_location_service/models/geofencing_v0_collections_put_geofences_request.py` |
| `BatchPutGeofenceResponse` | `amazon_location_service/models/batch_put_geofence_response.py` |
| `BatchPutGeofenceErrorBody` | `amazon_location_service/errors/batch_put_geofence_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.calculate_isolines

- **Route**: `POST /v2/isolines`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def calculate_isolines(*, key: str | None = None, body: V2IsolinesRequest | V2IsolinesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `CalculateIsolinesResponse`
- **Returns (raw)**: `ApiResult[CalculateIsolinesResponse, CalculateIsolinesErrorBody]`
- **Error**: `CalculateIsolinesErrorBody` — **Case A (typed)**
- **Error arms**: `GeoRoutesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2IsolinesRequest` | `amazon_location_service/models/v2_isolines_request.py` |
| `V2IsolinesRequestDict` | `amazon_location_service/models/v2_isolines_request.py` |
| `CalculateIsolinesResponse` | `amazon_location_service/models/calculate_isolines_response.py` |
| `CalculateIsolinesErrorBody` | `amazon_location_service/errors/calculate_isolines_error.py` |
| `GeoRoutesValidationException` | `amazon_location_service/models/geo_routes_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.calculate_route

- **Route**: `POST /routes/v0/calculators/{CalculatorName}/calculate/route`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def calculate_route(calculator_name: str, *, key: str | None = None, body: RoutesV0CalculatorsCalculateRouteRequest | RoutesV0CalculatorsCalculateRouteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `calculator_name`
- **Params**: `calculator_name` — path `CalculatorName` · `key` — query · `body` — JSON body
- **Returns (parsed)**: `CalculateRouteResponse`
- **Returns (raw)**: `ApiResult[CalculateRouteResponse, CalculateRouteErrorBody]`
- **Error**: `CalculateRouteErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutesV0CalculatorsCalculateRouteRequest` | `amazon_location_service/models/routes_v0_calculators_calculate_route_request.py` |
| `RoutesV0CalculatorsCalculateRouteRequestDict` | `amazon_location_service/models/routes_v0_calculators_calculate_route_request.py` |
| `CalculateRouteResponse` | `amazon_location_service/models/calculate_route_response.py` |
| `CalculateRouteErrorBody` | `amazon_location_service/errors/calculate_route_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.calculate_route_matrix

- **Route**: `POST /routes/v0/calculators/{CalculatorName}/calculate/route-matrix`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def calculate_route_matrix(calculator_name: str, *, key: str | None = None, body: RoutesV0CalculatorsCalculateRouteMatrixRequest | RoutesV0CalculatorsCalculateRouteMatrixRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `calculator_name`
- **Params**: `calculator_name` — path `CalculatorName` · `key` — query · `body` — JSON body
- **Returns (parsed)**: `CalculateRouteMatrixResponse`
- **Returns (raw)**: `ApiResult[CalculateRouteMatrixResponse, CalculateRouteMatrixErrorBody]`
- **Error**: `CalculateRouteMatrixErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutesV0CalculatorsCalculateRouteMatrixRequest` | `amazon_location_service/models/routes_v0_calculators_calculate_route_matrix_request.py` |
| `RoutesV0CalculatorsCalculateRouteMatrixRequestDict` | `amazon_location_service/models/routes_v0_calculators_calculate_route_matrix_request.py` |
| `CalculateRouteMatrixResponse` | `amazon_location_service/models/calculate_route_matrix_response.py` |
| `CalculateRouteMatrixErrorBody` | `amazon_location_service/errors/calculate_route_matrix_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.calculate_route_matrix_amazon_location_service_operations_api

- **Route**: `POST /v2/route-matrix`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def calculate_route_matrix_amazon_location_service_operations_api(*, key: str | None = None, body: V2RouteMatrixRequest | V2RouteMatrixRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `GeoRoutesCalculateRouteMatrixResponse`
- **Returns (raw)**: `ApiResult[GeoRoutesCalculateRouteMatrixResponse, CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody]`
- **Error**: `CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `GeoRoutesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2RouteMatrixRequest` | `amazon_location_service/models/v2_route_matrix_request.py` |
| `V2RouteMatrixRequestDict` | `amazon_location_service/models/v2_route_matrix_request.py` |
| `GeoRoutesCalculateRouteMatrixResponse` | `amazon_location_service/models/geo_routes_calculate_route_matrix_response.py` |
| `CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody` | `amazon_location_service/errors/calculate_route_matrix_amazon_location_service_operations_api_error.py` |
| `GeoRoutesValidationException` | `amazon_location_service/models/geo_routes_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.disassociate_tracker_consumer

- **Route**: `DELETE /tracking/v0/trackers/{TrackerName}/consumers/{ConsumerArn}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_tracker_consumer(tracker_name: str, consumer_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`, `consumer_arn`
- **Params**: `tracker_name` — path `TrackerName` · `consumer_arn` — path `ConsumerArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateTrackerConsumerErrorBody]`
- **Error**: `DisassociateTrackerConsumerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateTrackerConsumerErrorBody` | `amazon_location_service/errors/disassociate_tracker_consumer_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.forecast_geofence_events

- **Route**: `POST /geofencing/v0/collections/{CollectionName}/forecast-geofence-events`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def forecast_geofence_events(collection_name: str, *, body: GeofencingV0CollectionsForecastGeofenceEventsRequest | GeofencingV0CollectionsForecastGeofenceEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collection_name`
- **Params**: `collection_name` — path `CollectionName` · `body` — JSON body
- **Returns (parsed)**: `ForecastGeofenceEventsResponse`
- **Returns (raw)**: `ApiResult[ForecastGeofenceEventsResponse, ForecastGeofenceEventsErrorBody]`
- **Error**: `ForecastGeofenceEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeofencingV0CollectionsForecastGeofenceEventsRequest` | `amazon_location_service/models/geofencing_v0_collections_forecast_geofence_events_request.py` |
| `GeofencingV0CollectionsForecastGeofenceEventsRequestDict` | `amazon_location_service/models/geofencing_v0_collections_forecast_geofence_events_request.py` |
| `ForecastGeofenceEventsResponse` | `amazon_location_service/models/forecast_geofence_events_response.py` |
| `ForecastGeofenceEventsErrorBody` | `amazon_location_service/errors/forecast_geofence_events_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.geocode

- **Route**: `POST /v2/geocode`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def geocode(*, key: str | None = None, body: V2GeocodeRequest | V2GeocodeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `GeocodeResponse`
- **Returns (raw)**: `ApiResult[GeocodeResponse, GeocodeErrorBody]`
- **Error**: `GeocodeErrorBody` — **Case A (typed)**
- **Error arms**: `GeoPlacesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2GeocodeRequest` | `amazon_location_service/models/v2_geocode_request.py` |
| `V2GeocodeRequestDict` | `amazon_location_service/models/v2_geocode_request.py` |
| `GeocodeResponse` | `amazon_location_service/models/geocode_response.py` |
| `GeocodeErrorBody` | `amazon_location_service/errors/geocode_error.py` |
| `GeoPlacesValidationException` | `amazon_location_service/models/geo_places_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.get_device_position_history

- **Route**: `POST /tracking/v0/trackers/{TrackerName}/devices/{DeviceId}/list-positions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_device_position_history(tracker_name: str, device_id: str, *, body: TrackingV0TrackersDevicesListPositionsRequest | TrackingV0TrackersDevicesListPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`, `device_id`
- **Params**: `tracker_name` — path `TrackerName` · `device_id` — path `DeviceId` · `body` — JSON body
- **Returns (parsed)**: `GetDevicePositionHistoryResponse`
- **Returns (raw)**: `ApiResult[GetDevicePositionHistoryResponse, GetDevicePositionHistoryErrorBody]`
- **Error**: `GetDevicePositionHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersDevicesListPositionsRequest` | `amazon_location_service/models/tracking_v0_trackers_devices_list_positions_request.py` |
| `TrackingV0TrackersDevicesListPositionsRequestDict` | `amazon_location_service/models/tracking_v0_trackers_devices_list_positions_request.py` |
| `GetDevicePositionHistoryResponse` | `amazon_location_service/models/get_device_position_history_response.py` |
| `GetDevicePositionHistoryErrorBody` | `amazon_location_service/errors/get_device_position_history_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.get_geofence

- **Route**: `GET /geofencing/v0/collections/{CollectionName}/geofences/{GeofenceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_geofence(collection_name: str, geofence_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collection_name`, `geofence_id`
- **Params**: `collection_name` — path `CollectionName` · `geofence_id` — path `GeofenceId`
- **Returns (parsed)**: `GetGeofenceResponse`
- **Returns (raw)**: `ApiResult[GetGeofenceResponse, GetGeofenceErrorBody]`
- **Error**: `GetGeofenceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGeofenceResponse` | `amazon_location_service/models/get_geofence_response.py` |
| `GetGeofenceErrorBody` | `amazon_location_service/errors/get_geofence_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.get_glyphs

- **Route**: `GET /v2/glyphs/{FontStack}/{FontUnicodeRange}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_glyphs(font_stack: str, font_unicode_range: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `font_stack`, `font_unicode_range`
- **Params**: `font_stack` — path `FontStack` · `font_unicode_range` — path `FontUnicodeRange`
- **Returns (parsed)**: `GetGlyphsResponse`
- **Returns (raw)**: `ApiResult[GetGlyphsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `GetGlyphsResponse` | `amazon_location_service/models/get_glyphs_response.py` |

### client.operations.get_map_glyphs

- **Route**: `GET /maps/v0/maps/{MapName}/glyphs/{FontStack}/{FontUnicodeRange}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_map_glyphs(map_name: str, font_stack: str, font_unicode_range: str, *, key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `map_name`, `font_stack`, `font_unicode_range`
- **Params**: `map_name` — path `MapName` · `font_stack` — path `FontStack` · `font_unicode_range` — path `FontUnicodeRange` · `key` — query
- **Returns (parsed)**: `GetMapGlyphsResponse`
- **Returns (raw)**: `ApiResult[GetMapGlyphsResponse, GetMapGlyphsErrorBody]`
- **Error**: `GetMapGlyphsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMapGlyphsResponse` | `amazon_location_service/models/get_map_glyphs_response.py` |
| `GetMapGlyphsErrorBody` | `amazon_location_service/errors/get_map_glyphs_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.get_map_sprites

- **Route**: `GET /maps/v0/maps/{MapName}/sprites/{FileName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_map_sprites(map_name: str, file_name: str, *, key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `map_name`, `file_name`
- **Params**: `map_name` — path `MapName` · `file_name` — path `FileName` · `key` — query
- **Returns (parsed)**: `GetMapSpritesResponse`
- **Returns (raw)**: `ApiResult[GetMapSpritesResponse, GetMapSpritesErrorBody]`
- **Error**: `GetMapSpritesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMapSpritesResponse` | `amazon_location_service/models/get_map_sprites_response.py` |
| `GetMapSpritesErrorBody` | `amazon_location_service/errors/get_map_sprites_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.get_map_style_descriptor

- **Route**: `GET /maps/v0/maps/{MapName}/style-descriptor`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_map_style_descriptor(map_name: str, *, key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `map_name`
- **Params**: `map_name` — path `MapName` · `key` — query
- **Returns (parsed)**: `GetMapStyleDescriptorResponse`
- **Returns (raw)**: `ApiResult[GetMapStyleDescriptorResponse, GetMapStyleDescriptorErrorBody]`
- **Error**: `GetMapStyleDescriptorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMapStyleDescriptorResponse` | `amazon_location_service/models/get_map_style_descriptor_response.py` |
| `GetMapStyleDescriptorErrorBody` | `amazon_location_service/errors/get_map_style_descriptor_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.get_map_tile

- **Route**: `GET /maps/v0/maps/{MapName}/tiles/{Z}/{X}/{Y}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_map_tile(map_name: str, z: str, x: str, y: str, *, key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `map_name`, `z`, `x`, `y`
- **Params**: `map_name` — path `MapName` · `z` — path `Z` · `x` — path `X` · `y` — path `Y` · `key` — query
- **Returns (parsed)**: `GetMapTileResponse`
- **Returns (raw)**: `ApiResult[GetMapTileResponse, GetMapTileErrorBody]`
- **Error**: `GetMapTileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMapTileResponse` | `amazon_location_service/models/get_map_tile_response.py` |
| `GetMapTileErrorBody` | `amazon_location_service/errors/get_map_tile_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.get_sprites

- **Route**: `GET /v2/styles/{Style}/{ColorScheme}/{Variant}/sprites/{FileName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_sprites(file_name: str, style: StyleOrStr, color_scheme: ColorSchemeOrStr, variant: VariantOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_name`, `style`, `color_scheme`, `variant`
- **Params**: `file_name` — path `FileName` · `style` — path `Style` · `color_scheme` — path `ColorScheme` · `variant` — path `Variant`
- **Returns (parsed)**: `GetSpritesResponse`
- **Returns (raw)**: `ApiResult[GetSpritesResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `StyleOrStr` | `amazon_location_service/models/enums/style.py` |
| `ColorSchemeOrStr` | `amazon_location_service/models/enums/color_scheme.py` |
| `VariantOrStr` | `amazon_location_service/models/enums/variant.py` |
| `GetSpritesResponse` | `amazon_location_service/models/get_sprites_response.py` |

### client.operations.get_static_map

- **Route**: `GET /v2/static/{FileName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_static_map(file_name: str, height: int, width: int, *, bounding_box: str | None = None, bounded_positions: str | None = None, center: str | None = None, color_scheme: ColorSchemeVariantNzclcaOrStr | None = None, compact_overlay: str | None = None, crop_labels: bool | None = None, geojson_overlay: str | None = None, key: str | None = None, label_size: LabelSizeOrStr | None = None, lang: str | None = None, padding: int | None = None, political_view: str | None = None, pois: PoisOrStr | None = None, radius: int | None = None, scale_unit: ScaleUnitOrStr | None = None, style: StyleGetStaticMapOrStr | None = None, zoom: float | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_name`, `height`, `width`
- **Params**: `file_name` — path `FileName` · `height` — query · `width` — query · `bounding_box` — query `bounding-box` · `bounded_positions` — query `bounded-positions` · `center` — query · `color_scheme` — query `color-scheme` · `compact_overlay` — query `compact-overlay` · `crop_labels` — query `crop-labels` · `geojson_overlay` — query `geojson-overlay` · `key` — query · `label_size` — query `label-size` · `lang` — query · `padding` — query · `political_view` — query `political-view` · `pois` — query · `radius` — query · `scale_unit` — query `scale-unit` · `style` — query · `zoom` — query
- **Returns (parsed)**: `GetStaticMapResponse`
- **Returns (raw)**: `ApiResult[GetStaticMapResponse, GetStaticMapErrorBody]`
- **Error**: `GetStaticMapErrorBody` — **Case A (typed)**
- **Error arms**: `GeoMapsValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ColorSchemeVariantNzclcaOrStr` | `amazon_location_service/models/enums/color_scheme_variant_nzclca.py` |
| `LabelSizeOrStr` | `amazon_location_service/models/enums/label_size.py` |
| `PoisOrStr` | `amazon_location_service/models/enums/pois.py` |
| `ScaleUnitOrStr` | `amazon_location_service/models/enums/scale_unit.py` |
| `StyleGetStaticMapOrStr` | `amazon_location_service/models/enums/style_get_static_map.py` |
| `GetStaticMapResponse` | `amazon_location_service/models/get_static_map_response.py` |
| `GetStaticMapErrorBody` | `amazon_location_service/errors/get_static_map_error.py` |
| `GeoMapsValidationException` | `amazon_location_service/models/geo_maps_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.get_style_descriptor

- **Route**: `GET /v2/styles/{Style}/descriptor`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_style_descriptor(style: StyleOrStr, *, color_scheme: ColorSchemeVariantNzclcaOrStr | None = None, political_view: str | None = None, terrain: TerrainOrStr | None = None, contour_density: ContourDensityOrStr | None = None, traffic: TrafficOrStr | None = None, travel_modes: list[TravelModeOrStr] | None = None, buildings: BuildingsOrStr | None = None, poi_density: PoiDensityOrStr | None = None, poi_categories: list[PoiCategoryOrStr] | None = None, key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `style`
- **Params**: `style` — path `Style` · `color_scheme` — query `color-scheme` · `political_view` — query `political-view` · `terrain` — query · `contour_density` — query `contour-density` · `traffic` — query · `travel_modes` — query `travel-modes` · `buildings` — query · `poi_density` — query `poi-density` · `poi_categories` — query `poi-categories` · `key` — query
- **Returns (parsed)**: `GetStyleDescriptorResponse`
- **Returns (raw)**: `ApiResult[GetStyleDescriptorResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `StyleOrStr` | `amazon_location_service/models/enums/style.py` |
| `ColorSchemeVariantNzclcaOrStr` | `amazon_location_service/models/enums/color_scheme_variant_nzclca.py` |
| `TerrainOrStr` | `amazon_location_service/models/enums/terrain.py` |
| `ContourDensityOrStr` | `amazon_location_service/models/enums/contour_density.py` |
| `TrafficOrStr` | `amazon_location_service/models/enums/traffic.py` |
| `TravelModeOrStr` | `amazon_location_service/models/enums/travel_mode.py` |
| `BuildingsOrStr` | `amazon_location_service/models/enums/buildings.py` |
| `PoiDensityOrStr` | `amazon_location_service/models/enums/poi_density.py` |
| `PoiCategoryOrStr` | `amazon_location_service/models/enums/poi_category.py` |
| `GetStyleDescriptorResponse` | `amazon_location_service/models/get_style_descriptor_response.py` |

### client.operations.get_tile

- **Route**: `GET /v2/tiles/{Tileset}/{Z}/{X}/{Y}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_tile(tileset: str, z: str, x: str, y: str, *, additional_features: list[AdditionalFeatureOrStr] | None = None, key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tileset`, `z`, `x`, `y`
- **Params**: `tileset` — path `Tileset` · `z` — path `Z` · `x` — path `X` · `y` — path `Y` · `additional_features` — query `additional-features` · `key` — query
- **Returns (parsed)**: `GetTileResponse`
- **Returns (raw)**: `ApiResult[GetTileResponse, GetTileErrorBody]`
- **Error**: `GetTileErrorBody` — **Case A (typed)**
- **Error arms**: `GeoMapsValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AdditionalFeatureOrStr` | `amazon_location_service/models/enums/additional_feature.py` |
| `GetTileResponse` | `amazon_location_service/models/get_tile_response.py` |
| `GetTileErrorBody` | `amazon_location_service/errors/get_tile_error.py` |
| `GeoMapsValidationException` | `amazon_location_service/models/geo_maps_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.list_device_positions

- **Route**: `POST /tracking/v0/trackers/{TrackerName}/list-positions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_device_positions(tracker_name: str, *, body: TrackingV0TrackersListPositionsRequest | TrackingV0TrackersListPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName` · `body` — JSON body
- **Returns (parsed)**: `ListDevicePositionsResponse`
- **Returns (raw)**: `ApiResult[ListDevicePositionsResponse, ListDevicePositionsErrorBody]`
- **Error**: `ListDevicePositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersListPositionsRequest` | `amazon_location_service/models/tracking_v0_trackers_list_positions_request.py` |
| `TrackingV0TrackersListPositionsRequestDict` | `amazon_location_service/models/tracking_v0_trackers_list_positions_request.py` |
| `ListDevicePositionsResponse` | `amazon_location_service/models/list_device_positions_response.py` |
| `ListDevicePositionsErrorBody` | `amazon_location_service/errors/list_device_positions_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.list_geofences

- **Route**: `POST /geofencing/v0/collections/{CollectionName}/list-geofences`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_geofences(collection_name: str, *, body: GeofencingV0CollectionsListGeofencesRequest | GeofencingV0CollectionsListGeofencesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collection_name`
- **Params**: `collection_name` — path `CollectionName` · `body` — JSON body
- **Returns (parsed)**: `ListGeofencesResponse`
- **Returns (raw)**: `ApiResult[ListGeofencesResponse, ListGeofencesErrorBody]`
- **Error**: `ListGeofencesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeofencingV0CollectionsListGeofencesRequest` | `amazon_location_service/models/geofencing_v0_collections_list_geofences_request.py` |
| `GeofencingV0CollectionsListGeofencesRequestDict` | `amazon_location_service/models/geofencing_v0_collections_list_geofences_request.py` |
| `ListGeofencesResponse` | `amazon_location_service/models/list_geofences_response.py` |
| `ListGeofencesErrorBody` | `amazon_location_service/errors/list_geofences_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.list_tracker_consumers

- **Route**: `POST /tracking/v0/trackers/{TrackerName}/list-consumers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tracker_consumers(tracker_name: str, *, body: TrackingV0TrackersListConsumersRequest | TrackingV0TrackersListConsumersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName` · `body` — JSON body
- **Returns (parsed)**: `ListTrackerConsumersResponse`
- **Returns (raw)**: `ApiResult[ListTrackerConsumersResponse, ListTrackerConsumersErrorBody]`
- **Error**: `ListTrackerConsumersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersListConsumersRequest` | `amazon_location_service/models/tracking_v0_trackers_list_consumers_request.py` |
| `TrackingV0TrackersListConsumersRequestDict` | `amazon_location_service/models/tracking_v0_trackers_list_consumers_request.py` |
| `ListTrackerConsumersResponse` | `amazon_location_service/models/list_tracker_consumers_response.py` |
| `ListTrackerConsumersErrorBody` | `amazon_location_service/errors/list_tracker_consumers_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.optimize_waypoints

- **Route**: `POST /v2/optimize-waypoints`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def optimize_waypoints(*, key: str | None = None, body: V2OptimizeWaypointsRequest | V2OptimizeWaypointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `OptimizeWaypointsResponse`
- **Returns (raw)**: `ApiResult[OptimizeWaypointsResponse, OptimizeWaypointsErrorBody]`
- **Error**: `OptimizeWaypointsErrorBody` — **Case A (typed)**
- **Error arms**: `GeoRoutesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2OptimizeWaypointsRequest` | `amazon_location_service/models/v2_optimize_waypoints_request.py` |
| `V2OptimizeWaypointsRequestDict` | `amazon_location_service/models/v2_optimize_waypoints_request.py` |
| `OptimizeWaypointsResponse` | `amazon_location_service/models/optimize_waypoints_response.py` |
| `OptimizeWaypointsErrorBody` | `amazon_location_service/errors/optimize_waypoints_error.py` |
| `GeoRoutesValidationException` | `amazon_location_service/models/geo_routes_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.put_geofence

- **Route**: `PUT /geofencing/v0/collections/{CollectionName}/geofences/{GeofenceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_geofence(collection_name: str, geofence_id: str, *, body: GeofencingV0CollectionsGeofencesRequest | GeofencingV0CollectionsGeofencesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collection_name`, `geofence_id`
- **Params**: `collection_name` — path `CollectionName` · `geofence_id` — path `GeofenceId` · `body` — JSON body
- **Returns (parsed)**: `PutGeofenceResponse`
- **Returns (raw)**: `ApiResult[PutGeofenceResponse, PutGeofenceErrorBody]`
- **Error**: `PutGeofenceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeofencingV0CollectionsGeofencesRequest` | `amazon_location_service/models/geofencing_v0_collections_geofences_request.py` |
| `GeofencingV0CollectionsGeofencesRequestDict` | `amazon_location_service/models/geofencing_v0_collections_geofences_request.py` |
| `PutGeofenceResponse` | `amazon_location_service/models/put_geofence_response.py` |
| `PutGeofenceErrorBody` | `amazon_location_service/errors/put_geofence_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_location_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.reverse_geocode

- **Route**: `POST /v2/reverse-geocode`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def reverse_geocode(*, key: str | None = None, body: V2ReverseGeocodeRequest | V2ReverseGeocodeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `ReverseGeocodeResponse`
- **Returns (raw)**: `ApiResult[ReverseGeocodeResponse, ReverseGeocodeErrorBody]`
- **Error**: `ReverseGeocodeErrorBody` — **Case A (typed)**
- **Error arms**: `GeoPlacesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ReverseGeocodeRequest` | `amazon_location_service/models/v2_reverse_geocode_request.py` |
| `V2ReverseGeocodeRequestDict` | `amazon_location_service/models/v2_reverse_geocode_request.py` |
| `ReverseGeocodeResponse` | `amazon_location_service/models/reverse_geocode_response.py` |
| `ReverseGeocodeErrorBody` | `amazon_location_service/errors/reverse_geocode_error.py` |
| `GeoPlacesValidationException` | `amazon_location_service/models/geo_places_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.search_nearby

- **Route**: `POST /v2/search-nearby`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def search_nearby(*, key: str | None = None, body: V2SearchNearbyRequest | V2SearchNearbyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `SearchNearbyResponse`
- **Returns (raw)**: `ApiResult[SearchNearbyResponse, SearchNearbyErrorBody]`
- **Error**: `SearchNearbyErrorBody` — **Case A (typed)**
- **Error arms**: `GeoPlacesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2SearchNearbyRequest` | `amazon_location_service/models/v2_search_nearby_request.py` |
| `V2SearchNearbyRequestDict` | `amazon_location_service/models/v2_search_nearby_request.py` |
| `SearchNearbyResponse` | `amazon_location_service/models/search_nearby_response.py` |
| `SearchNearbyErrorBody` | `amazon_location_service/errors/search_nearby_error.py` |
| `GeoPlacesValidationException` | `amazon_location_service/models/geo_places_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.search_place_index_for_position

- **Route**: `POST /places/v0/indexes/{IndexName}/search/position`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_place_index_for_position(index_name: str, *, key: str | None = None, body: PlacesV0IndexesSearchPositionRequest | PlacesV0IndexesSearchPositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `index_name`
- **Params**: `index_name` — path `IndexName` · `key` — query · `body` — JSON body
- **Returns (parsed)**: `SearchPlaceIndexForPositionResponse`
- **Returns (raw)**: `ApiResult[SearchPlaceIndexForPositionResponse, SearchPlaceIndexForPositionErrorBody]`
- **Error**: `SearchPlaceIndexForPositionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PlacesV0IndexesSearchPositionRequest` | `amazon_location_service/models/places_v0_indexes_search_position_request.py` |
| `PlacesV0IndexesSearchPositionRequestDict` | `amazon_location_service/models/places_v0_indexes_search_position_request.py` |
| `SearchPlaceIndexForPositionResponse` | `amazon_location_service/models/search_place_index_for_position_response.py` |
| `SearchPlaceIndexForPositionErrorBody` | `amazon_location_service/errors/search_place_index_for_position_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.search_place_index_for_suggestions

- **Route**: `POST /places/v0/indexes/{IndexName}/search/suggestions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_place_index_for_suggestions(index_name: str, *, key: str | None = None, body: PlacesV0IndexesSearchSuggestionsRequest | PlacesV0IndexesSearchSuggestionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `index_name`
- **Params**: `index_name` — path `IndexName` · `key` — query · `body` — JSON body
- **Returns (parsed)**: `SearchPlaceIndexForSuggestionsResponse`
- **Returns (raw)**: `ApiResult[SearchPlaceIndexForSuggestionsResponse, SearchPlaceIndexForSuggestionsErrorBody]`
- **Error**: `SearchPlaceIndexForSuggestionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PlacesV0IndexesSearchSuggestionsRequest` | `amazon_location_service/models/places_v0_indexes_search_suggestions_request.py` |
| `PlacesV0IndexesSearchSuggestionsRequestDict` | `amazon_location_service/models/places_v0_indexes_search_suggestions_request.py` |
| `SearchPlaceIndexForSuggestionsResponse` | `amazon_location_service/models/search_place_index_for_suggestions_response.py` |
| `SearchPlaceIndexForSuggestionsErrorBody` | `amazon_location_service/errors/search_place_index_for_suggestions_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.search_text

- **Route**: `POST /v2/search-text`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def search_text(*, key: str | None = None, body: V2SearchTextRequest | V2SearchTextRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `SearchTextResponse`
- **Returns (raw)**: `ApiResult[SearchTextResponse, SearchTextErrorBody]`
- **Error**: `SearchTextErrorBody` — **Case A (typed)**
- **Error arms**: `GeoPlacesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2SearchTextRequest` | `amazon_location_service/models/v2_search_text_request.py` |
| `V2SearchTextRequestDict` | `amazon_location_service/models/v2_search_text_request.py` |
| `SearchTextResponse` | `amazon_location_service/models/search_text_response.py` |
| `SearchTextErrorBody` | `amazon_location_service/errors/search_text_error.py` |
| `GeoPlacesValidationException` | `amazon_location_service/models/geo_places_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.snap_to_roads

- **Route**: `POST /v2/snap-to-roads`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def snap_to_roads(*, key: str | None = None, body: V2SnapToRoadsRequest | V2SnapToRoadsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `SnapToRoadsResponse`
- **Returns (raw)**: `ApiResult[SnapToRoadsResponse, SnapToRoadsErrorBody]`
- **Error**: `SnapToRoadsErrorBody` — **Case A (typed)**
- **Error arms**: `GeoRoutesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2SnapToRoadsRequest` | `amazon_location_service/models/v2_snap_to_roads_request.py` |
| `V2SnapToRoadsRequestDict` | `amazon_location_service/models/v2_snap_to_roads_request.py` |
| `SnapToRoadsResponse` | `amazon_location_service/models/snap_to_roads_response.py` |
| `SnapToRoadsErrorBody` | `amazon_location_service/errors/snap_to_roads_error.py` |
| `GeoRoutesValidationException` | `amazon_location_service/models/geo_routes_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.operations.suggest

- **Route**: `POST /v2/suggest`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def suggest(*, key: str | None = None, body: V2SuggestRequest | V2SuggestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `key` — query · `body` — JSON body
- **Returns (parsed)**: `SuggestResponse`
- **Returns (raw)**: `ApiResult[SuggestResponse, SuggestErrorBody]`
- **Error**: `SuggestErrorBody` — **Case A (typed)**
- **Error arms**: `GeoPlacesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2SuggestRequest` | `amazon_location_service/models/v2_suggest_request.py` |
| `V2SuggestRequestDict` | `amazon_location_service/models/v2_suggest_request.py` |
| `SuggestResponse` | `amazon_location_service/models/suggest_response.py` |
| `SuggestErrorBody` | `amazon_location_service/errors/suggest_error.py` |
| `GeoPlacesValidationException` | `amazon_location_service/models/geo_places_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

