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
from ..errors.create_tracker2_error import CreateTracker2ErrorBody, create_tracker2_error_mapper
from ..errors.delete_tracker_error import DeleteTrackerErrorBody, delete_tracker_error_mapper
from ..errors.describe_tracker_error import DescribeTrackerErrorBody, describe_tracker_error_mapper
from ..errors.list_trackers2_error import ListTrackers2ErrorBody, list_trackers2_error_mapper
from ..errors.update_tracker_error import UpdateTrackerErrorBody, update_tracker_error_mapper
from ..models.create_tracker_response import CreateTrackerResponse
from ..models.describe_tracker_response import DescribeTrackerResponse
from ..models.list_trackers_response import ListTrackersResponse
from ..models.tracking_v0_list_trackers_request import TrackingV0ListTrackersRequest, TrackingV0ListTrackersRequestDict
from ..models.tracking_v0_trackers_request import TrackingV0TrackersRequest, TrackingV0TrackersRequestDict
from ..models.tracking_v0_trackers_request_update_tracker import (
    TrackingV0TrackersRequestUpdateTracker,
    TrackingV0TrackersRequestUpdateTrackerDict,
)
from ..models.update_tracker_response import UpdateTrackerResponse
from ..server.server import Server


class Tracking:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrackingWithRawResponse(client, server, auth)

    def create_tracker2(
        self,
        *,
        body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTrackerResponse:
        """Creates a tracker resource in your Amazon Web Services account, which lets you retrieve current and
        historical location of devices.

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
        return unwrap(self._with_raw_response.create_tracker2(body=body, request_options=request_options))

    def delete_tracker(
        self, tracker_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a tracker resource from your Amazon Web Services account. This operation deletes the resource
        permanently. If the tracker resource is in use, you may encounter an error. Make sure that the target resource
        isn't a dependency for your applications.

        Args:
            tracker_name: The name of the tracker resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_tracker(tracker_name, request_options=request_options))

    def describe_tracker(
        self, tracker_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeTrackerResponse:
        """Retrieves the tracker resource details.

        Args:
            tracker_name: The name of the tracker resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_tracker(tracker_name, request_options=request_options))

    def list_trackers2(
        self,
        *,
        body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTrackersResponse:
        """Lists tracker resources in your Amazon Web Services account.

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
        return unwrap(self._with_raw_response.list_trackers2(body=body, request_options=request_options))

    def update_tracker(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersRequestUpdateTracker | TrackingV0TrackersRequestUpdateTrackerDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateTrackerResponse:
        """Updates the specified properties of a given tracker resource.

        Args:
            tracker_name: The name of the tracker resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_tracker(tracker_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> TrackingWithRawResponse:
        return self._with_raw_response


class AsyncTracking:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrackingWithRawResponse(client, server, auth)

    async def create_tracker2(
        self,
        *,
        body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTrackerResponse:
        """Creates a tracker resource in your Amazon Web Services account, which lets you retrieve current and
        historical location of devices.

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
        return unwrap(await self._with_raw_response.create_tracker2(body=body, request_options=request_options))

    async def delete_tracker(
        self, tracker_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a tracker resource from your Amazon Web Services account. This operation deletes the resource
        permanently. If the tracker resource is in use, you may encounter an error. Make sure that the target resource
        isn't a dependency for your applications.

        Args:
            tracker_name: The name of the tracker resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_tracker(tracker_name, request_options=request_options))

    async def describe_tracker(
        self, tracker_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeTrackerResponse:
        """Retrieves the tracker resource details.

        Args:
            tracker_name: The name of the tracker resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_tracker(tracker_name, request_options=request_options))

    async def list_trackers2(
        self,
        *,
        body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTrackersResponse:
        """Lists tracker resources in your Amazon Web Services account.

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
        return unwrap(await self._with_raw_response.list_trackers2(body=body, request_options=request_options))

    async def update_tracker(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersRequestUpdateTracker | TrackingV0TrackersRequestUpdateTrackerDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateTrackerResponse:
        """Updates the specified properties of a given tracker resource.

        Args:
            tracker_name: The name of the tracker resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_tracker(tracker_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTrackingWithRawResponse:
        return self._with_raw_response


class TrackingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_tracker2(
        self,
        *,
        body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTrackerResponse, CreateTracker2ErrorBody]:
        """Creates a tracker resource in your Amazon Web Services account, which lets you retrieve current and
        historical location of devices.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTrackerResponse],
            error_mapper=create_tracker2_error_mapper,
            request_options=request_options,
        )

    def delete_tracker(
        self, tracker_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTrackerErrorBody]:
        """Deletes a tracker resource from your Amazon Web Services account. This operation deletes the resource
        permanently. If the tracker resource is in use, you may encounter an error. Make sure that the target resource
        isn't a dependency for your applications.

        Args:
            tracker_name: The name of the tracker resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_tracker_error_mapper,
            request_options=request_options,
        )

    def describe_tracker(
        self, tracker_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeTrackerResponse, DescribeTrackerErrorBody]:
        """Retrieves the tracker resource details.

        Args:
            tracker_name: The name of the tracker resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}"),
            path_params=[param[str]("TrackerName", tracker_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeTrackerResponse],
            error_mapper=describe_tracker_error_mapper,
            request_options=request_options,
        )

    def list_trackers2(
        self,
        *,
        body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrackersResponse, ListTrackers2ErrorBody]:
        """Lists tracker resources in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/list-trackers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTrackersResponse],
            error_mapper=list_trackers2_error_mapper,
            request_options=request_options,
        )

    def update_tracker(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersRequestUpdateTracker | TrackingV0TrackersRequestUpdateTrackerDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateTrackerResponse, UpdateTrackerErrorBody]:
        """Updates the specified properties of a given tracker resource.

        Args:
            tracker_name: The name of the tracker resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersRequestUpdateTracker | TrackingV0TrackersRequestUpdateTrackerDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateTrackerResponse],
            error_mapper=update_tracker_error_mapper,
            request_options=request_options,
        )


class AsyncTrackingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_tracker2(
        self,
        *,
        body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTrackerResponse, CreateTracker2ErrorBody]:
        """Creates a tracker resource in your Amazon Web Services account, which lets you retrieve current and
        historical location of devices.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTrackerResponse],
            error_mapper=create_tracker2_error_mapper,
            request_options=request_options,
        )

    async def delete_tracker(
        self, tracker_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTrackerErrorBody]:
        """Deletes a tracker resource from your Amazon Web Services account. This operation deletes the resource
        permanently. If the tracker resource is in use, you may encounter an error. Make sure that the target resource
        isn't a dependency for your applications.

        Args:
            tracker_name: The name of the tracker resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_tracker_error_mapper,
            request_options=request_options,
        )

    async def describe_tracker(
        self, tracker_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeTrackerResponse, DescribeTrackerErrorBody]:
        """Retrieves the tracker resource details.

        Args:
            tracker_name: The name of the tracker resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}"),
            path_params=[param[str]("TrackerName", tracker_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeTrackerResponse],
            error_mapper=describe_tracker_error_mapper,
            request_options=request_options,
        )

    async def list_trackers2(
        self,
        *,
        body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrackersResponse, ListTrackers2ErrorBody]:
        """Lists tracker resources in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/list-trackers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTrackersResponse],
            error_mapper=list_trackers2_error_mapper,
            request_options=request_options,
        )

    async def update_tracker(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersRequestUpdateTracker | TrackingV0TrackersRequestUpdateTrackerDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateTrackerResponse, UpdateTrackerErrorBody]:
        """Updates the specified properties of a given tracker resource.

        Args:
            tracker_name: The name of the tracker resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersRequestUpdateTracker | TrackingV0TrackersRequestUpdateTrackerDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateTrackerResponse],
            error_mapper=update_tracker_error_mapper,
            request_options=request_options,
        )
