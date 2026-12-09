<!-- Generated file — do not edit; regenerated with the SDK. -->

# Metadata — operations

Accessor: `client.metadata` · Source: `amazon_location_service/apis/metadata.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metadata.cancel_job

- **Route**: `POST /metadata/v0/jobs/cancel-job`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_job(*, body: MetadataV0JobsCancelJobRequest | MetadataV0JobsCancelJobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CancelJobResponse`
- **Returns (raw)**: `ApiResult[CancelJobResponse, CancelJobErrorBody]`
- **Error**: `CancelJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataV0JobsCancelJobRequest` | `amazon_location_service/models/metadata_v0_jobs_cancel_job_request.py` |
| `MetadataV0JobsCancelJobRequestDict` | `amazon_location_service/models/metadata_v0_jobs_cancel_job_request.py` |
| `CancelJobResponse` | `amazon_location_service/models/cancel_job_response.py` |
| `CancelJobErrorBody` | `amazon_location_service/errors/cancel_job_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.metadata.create_key

- **Route**: `POST /metadata/v0/keys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_key(*, body: MetadataV0KeysRequest | MetadataV0KeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateKeyResponse`
- **Returns (raw)**: `ApiResult[CreateKeyResponse, CreateKeyErrorBody]`
- **Error**: `CreateKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataV0KeysRequest` | `amazon_location_service/models/metadata_v0_keys_request.py` |
| `MetadataV0KeysRequestDict` | `amazon_location_service/models/metadata_v0_keys_request.py` |
| `CreateKeyResponse` | `amazon_location_service/models/create_key_response.py` |
| `CreateKeyErrorBody` | `amazon_location_service/errors/create_key_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_location_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_location_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.metadata.delete_key

- **Route**: `DELETE /metadata/v0/keys/{KeyName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_key(key_name: str, *, force_delete: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `key_name`
- **Params**: `key_name` — path `KeyName` · `force_delete` — query `forceDelete`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteKeyErrorBody]`
- **Error**: `DeleteKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteKeyErrorBody` | `amazon_location_service/errors/delete_key_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.metadata.describe_key

- **Route**: `GET /metadata/v0/keys/{KeyName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_key(key_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `key_name`
- **Params**: `key_name` — path `KeyName`
- **Returns (parsed)**: `DescribeKeyResponse`
- **Returns (raw)**: `ApiResult[DescribeKeyResponse, DescribeKeyErrorBody]`
- **Error**: `DescribeKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeKeyResponse` | `amazon_location_service/models/describe_key_response.py` |
| `DescribeKeyErrorBody` | `amazon_location_service/errors/describe_key_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.metadata.get_job

- **Route**: `GET /metadata/v0/jobs/{JobId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `JobId`
- **Returns (parsed)**: `GetJobResponse`
- **Returns (raw)**: `ApiResult[GetJobResponse, GetJobErrorBody]`
- **Error**: `GetJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetJobResponse` | `amazon_location_service/models/get_job_response.py` |
| `GetJobErrorBody` | `amazon_location_service/errors/get_job_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.metadata.list_jobs

- **Route**: `POST /metadata/v0/jobs/list-jobs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_jobs(*, body: MetadataV0JobsListJobsRequest | MetadataV0JobsListJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListJobsResponse`
- **Returns (raw)**: `ApiResult[ListJobsResponse, ListJobsErrorBody]`
- **Error**: `ListJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataV0JobsListJobsRequest` | `amazon_location_service/models/metadata_v0_jobs_list_jobs_request.py` |
| `MetadataV0JobsListJobsRequestDict` | `amazon_location_service/models/metadata_v0_jobs_list_jobs_request.py` |
| `ListJobsResponse` | `amazon_location_service/models/list_jobs_response.py` |
| `ListJobsErrorBody` | `amazon_location_service/errors/list_jobs_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.metadata.list_keys

- **Route**: `POST /metadata/v0/list-keys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_keys(*, body: MetadataV0ListKeysRequest | MetadataV0ListKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListKeysResponse`
- **Returns (raw)**: `ApiResult[ListKeysResponse, ListKeysErrorBody]`
- **Error**: `ListKeysErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataV0ListKeysRequest` | `amazon_location_service/models/metadata_v0_list_keys_request.py` |
| `MetadataV0ListKeysRequestDict` | `amazon_location_service/models/metadata_v0_list_keys_request.py` |
| `ListKeysResponse` | `amazon_location_service/models/list_keys_response.py` |
| `ListKeysErrorBody` | `amazon_location_service/errors/list_keys_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.metadata.start_job

- **Route**: `POST /metadata/v0/jobs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_job(*, body: MetadataV0JobsRequest | MetadataV0JobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartJobResponse`
- **Returns (raw)**: `ApiResult[StartJobResponse, StartJobErrorBody]`
- **Error**: `StartJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataV0JobsRequest` | `amazon_location_service/models/metadata_v0_jobs_request.py` |
| `MetadataV0JobsRequestDict` | `amazon_location_service/models/metadata_v0_jobs_request.py` |
| `StartJobResponse` | `amazon_location_service/models/start_job_response.py` |
| `StartJobErrorBody` | `amazon_location_service/errors/start_job_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.metadata.update_key

- **Route**: `PATCH /metadata/v0/keys/{KeyName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_key(key_name: str, *, body: MetadataV0KeysRequestUpdateKey | MetadataV0KeysRequestUpdateKeyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `key_name`
- **Params**: `key_name` — path `KeyName` · `body` — JSON body
- **Returns (parsed)**: `UpdateKeyResponse`
- **Returns (raw)**: `ApiResult[UpdateKeyResponse, UpdateKeyErrorBody]`
- **Error**: `UpdateKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataV0KeysRequestUpdateKey` | `amazon_location_service/models/metadata_v0_keys_request_update_key.py` |
| `MetadataV0KeysRequestUpdateKeyDict` | `amazon_location_service/models/metadata_v0_keys_request_update_key.py` |
| `UpdateKeyResponse` | `amazon_location_service/models/update_key_response.py` |
| `UpdateKeyErrorBody` | `amazon_location_service/errors/update_key_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

