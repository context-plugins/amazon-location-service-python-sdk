from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.cancel_job_error import CancelJobErrorBody, cancel_job_error_mapper
from ..errors.create_key_error import CreateKeyErrorBody, create_key_error_mapper
from ..errors.delete_key_error import DeleteKeyErrorBody, delete_key_error_mapper
from ..errors.describe_key_error import DescribeKeyErrorBody, describe_key_error_mapper
from ..errors.get_job_error import GetJobErrorBody, get_job_error_mapper
from ..errors.list_jobs_error import ListJobsErrorBody, list_jobs_error_mapper
from ..errors.list_keys_error import ListKeysErrorBody, list_keys_error_mapper
from ..errors.start_job_error import StartJobErrorBody, start_job_error_mapper
from ..errors.update_key_error import UpdateKeyErrorBody, update_key_error_mapper
from ..models.cancel_job_response import CancelJobResponse
from ..models.create_key_response import CreateKeyResponse
from ..models.describe_key_response import DescribeKeyResponse
from ..models.get_job_response import GetJobResponse
from ..models.list_jobs_response import ListJobsResponse
from ..models.list_keys_response import ListKeysResponse
from ..models.metadata_v0_jobs_cancel_job_request import (
    MetadataV0JobsCancelJobRequest,
    MetadataV0JobsCancelJobRequestDict,
)
from ..models.metadata_v0_jobs_list_jobs_request import MetadataV0JobsListJobsRequest, MetadataV0JobsListJobsRequestDict
from ..models.metadata_v0_jobs_request import MetadataV0JobsRequest, MetadataV0JobsRequestDict
from ..models.metadata_v0_keys_request import MetadataV0KeysRequest, MetadataV0KeysRequestDict
from ..models.metadata_v0_keys_request_update_key import (
    MetadataV0KeysRequestUpdateKey,
    MetadataV0KeysRequestUpdateKeyDict,
)
from ..models.metadata_v0_list_keys_request import MetadataV0ListKeysRequest, MetadataV0ListKeysRequestDict
from ..models.start_job_response import StartJobResponse
from ..models.update_key_response import UpdateKeyResponse
from ..server.server import Server


class Metadata:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetadataWithRawResponse(client, server, auth)

    def cancel_job(
        self,
        *,
        body: MetadataV0JobsCancelJobRequest | MetadataV0JobsCancelJobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelJobResponse:
        """CancelJob cancels a job that is currently running or pending. If the job is already in a terminal state
        (Completed, Failed, or Cancelled), the operation returns successfully with the current status. For more
        information, see Job concepts in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.cancel_job(body=body, request_options=request_options))

    def create_key(
        self,
        *,
        body: MetadataV0KeysRequest | MetadataV0KeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateKeyResponse:
        """Creates an API key resource in your Amazon Web Services account, which lets you grant actions for Amazon
        Location resources to the API key bearer. For more information, see Use API keys to authenticate in the Amazon
        Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_key(body=body, request_options=request_options))

    def delete_key(
        self, key_name: str, *, force_delete: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified API key. The API key must have been deactivated more than 90 days previously. For more
        information, see Use API keys to authenticate in the Amazon Location Service Developer Guide.

        Args:
            key_name: The name of the API key to delete.
            force_delete: ForceDelete bypasses an API key's expiry conditions and deletes the key. Set the parameter
                true to delete the key or to false to not preemptively delete the API key. Valid values: true, or false.
                Required: No This action is irreversible. Only use ForceDelete if you are certain the key is no longer
                in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_key(key_name, force_delete=force_delete, request_options=request_options)
        )

    def describe_key(
        self, key_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeKeyResponse:
        """Retrieves the API key resource details. For more information, see Use API keys to authenticate in the Amazon
        Location Service Developer Guide.

        Args:
            key_name: The name of the API key resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_key(key_name, request_options=request_options))

    def get_job(self, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetJobResponse:
        """GetJob retrieves detailed information about a specific job, including its current status, configuration, and
        error information if the job failed. For more information, see Job concepts in the Amazon Location Service
        Developer Guide.

        Args:
            job_id: The unique identifier of the job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_job(job_id, request_options=request_options))

    def list_jobs(
        self,
        *,
        body: MetadataV0JobsListJobsRequest | MetadataV0JobsListJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """ListJobs retrieves a list of jobs with optional filtering and pagination support. For more information, see
        Job concepts in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.list_jobs(body=body, request_options=request_options))

    def list_keys(
        self,
        *,
        body: MetadataV0ListKeysRequest | MetadataV0ListKeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListKeysResponse:
        """Lists API key resources in your Amazon Web Services account. For more information, see Use API keys to
        authenticate in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.list_keys(body=body, request_options=request_options))

    def start_job(
        self,
        *,
        body: MetadataV0JobsRequest | MetadataV0JobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartJobResponse:
        """StartJob starts a new asynchronous bulk processing job. You specify the input data location in Amazon S3, the
        action to perform, and the output location where results are written. For more information, see Job concepts in
        the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.start_job(body=body, request_options=request_options))

    def update_key(
        self,
        key_name: str,
        *,
        body: MetadataV0KeysRequestUpdateKey | MetadataV0KeysRequestUpdateKeyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateKeyResponse:
        """Updates the specified properties of a given API key resource.

        Args:
            key_name: The name of the API key resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_key(key_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MetadataWithRawResponse:
        return self._with_raw_response


class AsyncMetadata:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetadataWithRawResponse(client, server, auth)

    async def cancel_job(
        self,
        *,
        body: MetadataV0JobsCancelJobRequest | MetadataV0JobsCancelJobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelJobResponse:
        """CancelJob cancels a job that is currently running or pending. If the job is already in a terminal state
        (Completed, Failed, or Cancelled), the operation returns successfully with the current status. For more
        information, see Job concepts in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.cancel_job(body=body, request_options=request_options))

    async def create_key(
        self,
        *,
        body: MetadataV0KeysRequest | MetadataV0KeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateKeyResponse:
        """Creates an API key resource in your Amazon Web Services account, which lets you grant actions for Amazon
        Location resources to the API key bearer. For more information, see Use API keys to authenticate in the Amazon
        Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_key(body=body, request_options=request_options))

    async def delete_key(
        self,
        key_name: str,
        *,
        force_delete: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified API key. The API key must have been deactivated more than 90 days previously. For more
        information, see Use API keys to authenticate in the Amazon Location Service Developer Guide.

        Args:
            key_name: The name of the API key to delete.
            force_delete: ForceDelete bypasses an API key's expiry conditions and deletes the key. Set the parameter
                true to delete the key or to false to not preemptively delete the API key. Valid values: true, or false.
                Required: No This action is irreversible. Only use ForceDelete if you are certain the key is no longer
                in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_key(
                key_name, force_delete=force_delete, request_options=request_options
            ),
        )

    async def describe_key(
        self, key_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeKeyResponse:
        """Retrieves the API key resource details. For more information, see Use API keys to authenticate in the Amazon
        Location Service Developer Guide.

        Args:
            key_name: The name of the API key resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_key(key_name, request_options=request_options))

    async def get_job(self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> GetJobResponse:
        """GetJob retrieves detailed information about a specific job, including its current status, configuration, and
        error information if the job failed. For more information, see Job concepts in the Amazon Location Service
        Developer Guide.

        Args:
            job_id: The unique identifier of the job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_job(job_id, request_options=request_options))

    async def list_jobs(
        self,
        *,
        body: MetadataV0JobsListJobsRequest | MetadataV0JobsListJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """ListJobs retrieves a list of jobs with optional filtering and pagination support. For more information, see
        Job concepts in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_jobs(body=body, request_options=request_options))

    async def list_keys(
        self,
        *,
        body: MetadataV0ListKeysRequest | MetadataV0ListKeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListKeysResponse:
        """Lists API key resources in your Amazon Web Services account. For more information, see Use API keys to
        authenticate in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_keys(body=body, request_options=request_options))

    async def start_job(
        self,
        *,
        body: MetadataV0JobsRequest | MetadataV0JobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartJobResponse:
        """StartJob starts a new asynchronous bulk processing job. You specify the input data location in Amazon S3, the
        action to perform, and the output location where results are written. For more information, see Job concepts in
        the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.start_job(body=body, request_options=request_options))

    async def update_key(
        self,
        key_name: str,
        *,
        body: MetadataV0KeysRequestUpdateKey | MetadataV0KeysRequestUpdateKeyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateKeyResponse:
        """Updates the specified properties of a given API key resource.

        Args:
            key_name: The name of the API key resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_key(key_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMetadataWithRawResponse:
        return self._with_raw_response


class MetadataWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_job(
        self,
        *,
        body: MetadataV0JobsCancelJobRequest | MetadataV0JobsCancelJobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelJobResponse, CancelJobErrorBody]:
        """CancelJob cancels a job that is currently running or pending. If the job is already in a terminal state
        (Completed, Failed, or Cancelled), the operation returns successfully with the current status. For more
        information, see Job concepts in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metadata/v0/jobs/cancel-job"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0JobsCancelJobRequest | MetadataV0JobsCancelJobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelJobResponse],
            error_mapper=cancel_job_error_mapper,
            request_options=request_options,
        )

    def create_key(
        self,
        *,
        body: MetadataV0KeysRequest | MetadataV0KeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateKeyResponse, CreateKeyErrorBody]:
        """Creates an API key resource in your Amazon Web Services account, which lets you grant actions for Amazon
        Location resources to the API key bearer. For more information, see Use API keys to authenticate in the Amazon
        Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metadata/v0/keys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0KeysRequest | MetadataV0KeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateKeyResponse],
            error_mapper=create_key_error_mapper,
            request_options=request_options,
        )

    def delete_key(
        self, key_name: str, *, force_delete: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteKeyErrorBody]:
        """Deletes the specified API key. The API key must have been deactivated more than 90 days previously. For more
        information, see Use API keys to authenticate in the Amazon Location Service Developer Guide.

        Args:
            key_name: The name of the API key to delete.
            force_delete: ForceDelete bypasses an API key's expiry conditions and deletes the key. Set the parameter
                true to delete the key or to false to not preemptively delete the API key. Valid values: true, or false.
                Required: No This action is irreversible. Only use ForceDelete if you are certain the key is no longer
                in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/metadata/v0/keys/{KeyName}"),
            path_params=[param[str]("KeyName", key_name)],
            query_params=[param[bool | None]("forceDelete", force_delete)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_key_error_mapper,
            request_options=request_options,
        )

    def describe_key(
        self, key_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeKeyResponse, DescribeKeyErrorBody]:
        """Retrieves the API key resource details. For more information, see Use API keys to authenticate in the Amazon
        Location Service Developer Guide.

        Args:
            key_name: The name of the API key resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/metadata/v0/keys/{KeyName}"),
            path_params=[param[str]("KeyName", key_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeKeyResponse],
            error_mapper=describe_key_error_mapper,
            request_options=request_options,
        )

    def get_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetJobResponse, GetJobErrorBody]:
        """GetJob retrieves detailed information about a specific job, including its current status, configuration, and
        error information if the job failed. For more information, see Job concepts in the Amazon Location Service
        Developer Guide.

        Args:
            job_id: The unique identifier of the job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/metadata/v0/jobs/{JobId}"),
            path_params=[param[str]("JobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetJobResponse],
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    def list_jobs(
        self,
        *,
        body: MetadataV0JobsListJobsRequest | MetadataV0JobsListJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """ListJobs retrieves a list of jobs with optional filtering and pagination support. For more information, see
        Job concepts in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metadata/v0/jobs/list-jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0JobsListJobsRequest | MetadataV0JobsListJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    def list_keys(
        self,
        *,
        body: MetadataV0ListKeysRequest | MetadataV0ListKeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListKeysResponse, ListKeysErrorBody]:
        """Lists API key resources in your Amazon Web Services account. For more information, see Use API keys to
        authenticate in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metadata/v0/list-keys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0ListKeysRequest | MetadataV0ListKeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListKeysResponse],
            error_mapper=list_keys_error_mapper,
            request_options=request_options,
        )

    def start_job(
        self,
        *,
        body: MetadataV0JobsRequest | MetadataV0JobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartJobResponse, StartJobErrorBody]:
        """StartJob starts a new asynchronous bulk processing job. You specify the input data location in Amazon S3, the
        action to perform, and the output location where results are written. For more information, see Job concepts in
        the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metadata/v0/jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0JobsRequest | MetadataV0JobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartJobResponse],
            error_mapper=start_job_error_mapper,
            request_options=request_options,
        )

    def update_key(
        self,
        key_name: str,
        *,
        body: MetadataV0KeysRequestUpdateKey | MetadataV0KeysRequestUpdateKeyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateKeyResponse, UpdateKeyErrorBody]:
        """Updates the specified properties of a given API key resource.

        Args:
            key_name: The name of the API key resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/metadata/v0/keys/{KeyName}"),
            path_params=[param[str]("KeyName", key_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0KeysRequestUpdateKey | MetadataV0KeysRequestUpdateKeyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateKeyResponse],
            error_mapper=update_key_error_mapper,
            request_options=request_options,
        )


class AsyncMetadataWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_job(
        self,
        *,
        body: MetadataV0JobsCancelJobRequest | MetadataV0JobsCancelJobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelJobResponse, CancelJobErrorBody]:
        """CancelJob cancels a job that is currently running or pending. If the job is already in a terminal state
        (Completed, Failed, or Cancelled), the operation returns successfully with the current status. For more
        information, see Job concepts in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metadata/v0/jobs/cancel-job"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0JobsCancelJobRequest | MetadataV0JobsCancelJobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelJobResponse],
            error_mapper=cancel_job_error_mapper,
            request_options=request_options,
        )

    async def create_key(
        self,
        *,
        body: MetadataV0KeysRequest | MetadataV0KeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateKeyResponse, CreateKeyErrorBody]:
        """Creates an API key resource in your Amazon Web Services account, which lets you grant actions for Amazon
        Location resources to the API key bearer. For more information, see Use API keys to authenticate in the Amazon
        Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metadata/v0/keys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0KeysRequest | MetadataV0KeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateKeyResponse],
            error_mapper=create_key_error_mapper,
            request_options=request_options,
        )

    async def delete_key(
        self,
        key_name: str,
        *,
        force_delete: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteKeyErrorBody]:
        """Deletes the specified API key. The API key must have been deactivated more than 90 days previously. For more
        information, see Use API keys to authenticate in the Amazon Location Service Developer Guide.

        Args:
            key_name: The name of the API key to delete.
            force_delete: ForceDelete bypasses an API key's expiry conditions and deletes the key. Set the parameter
                true to delete the key or to false to not preemptively delete the API key. Valid values: true, or false.
                Required: No This action is irreversible. Only use ForceDelete if you are certain the key is no longer
                in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/metadata/v0/keys/{KeyName}"),
            path_params=[param[str]("KeyName", key_name)],
            query_params=[param[bool | None]("forceDelete", force_delete)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_key_error_mapper,
            request_options=request_options,
        )

    async def describe_key(
        self, key_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeKeyResponse, DescribeKeyErrorBody]:
        """Retrieves the API key resource details. For more information, see Use API keys to authenticate in the Amazon
        Location Service Developer Guide.

        Args:
            key_name: The name of the API key resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/metadata/v0/keys/{KeyName}"),
            path_params=[param[str]("KeyName", key_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeKeyResponse],
            error_mapper=describe_key_error_mapper,
            request_options=request_options,
        )

    async def get_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetJobResponse, GetJobErrorBody]:
        """GetJob retrieves detailed information about a specific job, including its current status, configuration, and
        error information if the job failed. For more information, see Job concepts in the Amazon Location Service
        Developer Guide.

        Args:
            job_id: The unique identifier of the job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/metadata/v0/jobs/{JobId}"),
            path_params=[param[str]("JobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetJobResponse],
            error_mapper=get_job_error_mapper,
            request_options=request_options,
        )

    async def list_jobs(
        self,
        *,
        body: MetadataV0JobsListJobsRequest | MetadataV0JobsListJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """ListJobs retrieves a list of jobs with optional filtering and pagination support. For more information, see
        Job concepts in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metadata/v0/jobs/list-jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0JobsListJobsRequest | MetadataV0JobsListJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_keys(
        self,
        *,
        body: MetadataV0ListKeysRequest | MetadataV0ListKeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListKeysResponse, ListKeysErrorBody]:
        """Lists API key resources in your Amazon Web Services account. For more information, see Use API keys to
        authenticate in the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metadata/v0/list-keys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0ListKeysRequest | MetadataV0ListKeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListKeysResponse],
            error_mapper=list_keys_error_mapper,
            request_options=request_options,
        )

    async def start_job(
        self,
        *,
        body: MetadataV0JobsRequest | MetadataV0JobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartJobResponse, StartJobErrorBody]:
        """StartJob starts a new asynchronous bulk processing job. You specify the input data location in Amazon S3, the
        action to perform, and the output location where results are written. For more information, see Job concepts in
        the Amazon Location Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metadata/v0/jobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0JobsRequest | MetadataV0JobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartJobResponse],
            error_mapper=start_job_error_mapper,
            request_options=request_options,
        )

    async def update_key(
        self,
        key_name: str,
        *,
        body: MetadataV0KeysRequestUpdateKey | MetadataV0KeysRequestUpdateKeyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateKeyResponse, UpdateKeyErrorBody]:
        """Updates the specified properties of a given API key resource.

        Args:
            key_name: The name of the API key resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/metadata/v0/keys/{KeyName}"),
            path_params=[param[str]("KeyName", key_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataV0KeysRequestUpdateKey | MetadataV0KeysRequestUpdateKeyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateKeyResponse],
            error_mapper=update_key_error_mapper,
            request_options=request_options,
        )
