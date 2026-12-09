<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tracking — operations

Accessor: `client.tracking` · Source: `amazon_location_service/apis/tracking.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tracking.create_tracker2

- **Route**: `POST /tracking/v0/trackers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_tracker2(*, body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateTrackerResponse`
- **Returns (raw)**: `ApiResult[CreateTrackerResponse, CreateTracker2ErrorBody]`
- **Error**: `CreateTracker2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersRequest` | `amazon_location_service/models/tracking_v0_trackers_request.py` |
| `TrackingV0TrackersRequestDict` | `amazon_location_service/models/tracking_v0_trackers_request.py` |
| `CreateTrackerResponse` | `amazon_location_service/models/create_tracker_response.py` |
| `CreateTracker2ErrorBody` | `amazon_location_service/errors/create_tracker2_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_location_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_location_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.tracking.delete_tracker

- **Route**: `DELETE /tracking/v0/trackers/{TrackerName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_tracker(tracker_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTrackerErrorBody]`
- **Error**: `DeleteTrackerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTrackerErrorBody` | `amazon_location_service/errors/delete_tracker_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.tracking.describe_tracker

- **Route**: `GET /tracking/v0/trackers/{TrackerName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_tracker(tracker_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName`
- **Returns (parsed)**: `DescribeTrackerResponse`
- **Returns (raw)**: `ApiResult[DescribeTrackerResponse, DescribeTrackerErrorBody]`
- **Error**: `DescribeTrackerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeTrackerResponse` | `amazon_location_service/models/describe_tracker_response.py` |
| `DescribeTrackerErrorBody` | `amazon_location_service/errors/describe_tracker_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.tracking.list_trackers2

- **Route**: `POST /tracking/v0/list-trackers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_trackers2(*, body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListTrackersResponse`
- **Returns (raw)**: `ApiResult[ListTrackersResponse, ListTrackers2ErrorBody]`
- **Error**: `ListTrackers2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0ListTrackersRequest` | `amazon_location_service/models/tracking_v0_list_trackers_request.py` |
| `TrackingV0ListTrackersRequestDict` | `amazon_location_service/models/tracking_v0_list_trackers_request.py` |
| `ListTrackersResponse` | `amazon_location_service/models/list_trackers_response.py` |
| `ListTrackers2ErrorBody` | `amazon_location_service/errors/list_trackers2_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.tracking.update_tracker

- **Route**: `PATCH /tracking/v0/trackers/{TrackerName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_tracker(tracker_name: str, *, body: TrackingV0TrackersRequestUpdateTracker | TrackingV0TrackersRequestUpdateTrackerDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName` · `body` — JSON body
- **Returns (parsed)**: `UpdateTrackerResponse`
- **Returns (raw)**: `ApiResult[UpdateTrackerResponse, UpdateTrackerErrorBody]`
- **Error**: `UpdateTrackerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersRequestUpdateTracker` | `amazon_location_service/models/tracking_v0_trackers_request_update_tracker.py` |
| `TrackingV0TrackersRequestUpdateTrackerDict` | `amazon_location_service/models/tracking_v0_trackers_request_update_tracker.py` |
| `UpdateTrackerResponse` | `amazon_location_service/models/update_tracker_response.py` |
| `UpdateTrackerErrorBody` | `amazon_location_service/errors/update_tracker_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

