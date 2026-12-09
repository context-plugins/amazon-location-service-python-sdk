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
from ..errors.create_geofence_collection_error import (
    CreateGeofenceCollectionErrorBody,
    create_geofence_collection_error_mapper,
)
from ..errors.delete_geofence_collection_error import (
    DeleteGeofenceCollectionErrorBody,
    delete_geofence_collection_error_mapper,
)
from ..errors.describe_geofence_collection_error import (
    DescribeGeofenceCollectionErrorBody,
    describe_geofence_collection_error_mapper,
)
from ..errors.list_geofence_collections_error import (
    ListGeofenceCollectionsErrorBody,
    list_geofence_collections_error_mapper,
)
from ..errors.update_geofence_collection_error import (
    UpdateGeofenceCollectionErrorBody,
    update_geofence_collection_error_mapper,
)
from ..models.create_geofence_collection_response import CreateGeofenceCollectionResponse
from ..models.describe_geofence_collection_response import DescribeGeofenceCollectionResponse
from ..models.geofencing_v0_collections_request import (
    GeofencingV0CollectionsRequest,
    GeofencingV0CollectionsRequestDict,
)
from ..models.geofencing_v0_collections_request_update_geofence_collection import (
    GeofencingV0CollectionsRequestUpdateGeofenceCollection,
    GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict,
)
from ..models.geofencing_v0_list_collections_request import (
    GeofencingV0ListCollectionsRequest,
    GeofencingV0ListCollectionsRequestDict,
)
from ..models.list_geofence_collections_response import ListGeofenceCollectionsResponse
from ..models.update_geofence_collection_response import UpdateGeofenceCollectionResponse
from ..server.server import Server


class Geofencing:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GeofencingWithRawResponse(client, server, auth)

    def create_geofence_collection(
        self,
        *,
        body: GeofencingV0CollectionsRequest | GeofencingV0CollectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGeofenceCollectionResponse:
        """Creates a geofence collection, which manages and stores geofences.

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
        return unwrap(self._with_raw_response.create_geofence_collection(body=body, request_options=request_options))

    def delete_geofence_collection(
        self, collection_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a geofence collection from your Amazon Web Services account. This operation deletes the resource
        permanently. If the geofence collection is the target of a tracker resource, the devices will no longer be
        monitored.

        Args:
            collection_name: The name of the geofence collection to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_geofence_collection(collection_name, request_options=request_options)
        )

    def describe_geofence_collection(
        self, collection_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeGeofenceCollectionResponse:
        """Retrieves the geofence collection details.

        Args:
            collection_name: The name of the geofence collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_geofence_collection(collection_name, request_options=request_options)
        )

    def list_geofence_collections(
        self,
        *,
        body: GeofencingV0ListCollectionsRequest | GeofencingV0ListCollectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGeofenceCollectionsResponse:
        """Lists geofence collections in your Amazon Web Services account.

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
        return unwrap(self._with_raw_response.list_geofence_collections(body=body, request_options=request_options))

    def update_geofence_collection(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsRequestUpdateGeofenceCollection
            | GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGeofenceCollectionResponse:
        """Updates the specified properties of a given geofence collection.

        Args:
            collection_name: The name of the geofence collection to update.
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
            self._with_raw_response.update_geofence_collection(
                collection_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> GeofencingWithRawResponse:
        return self._with_raw_response


class AsyncGeofencing:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGeofencingWithRawResponse(client, server, auth)

    async def create_geofence_collection(
        self,
        *,
        body: GeofencingV0CollectionsRequest | GeofencingV0CollectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGeofenceCollectionResponse:
        """Creates a geofence collection, which manages and stores geofences.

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
        return unwrap(
            await self._with_raw_response.create_geofence_collection(body=body, request_options=request_options)
        )

    async def delete_geofence_collection(
        self, collection_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a geofence collection from your Amazon Web Services account. This operation deletes the resource
        permanently. If the geofence collection is the target of a tracker resource, the devices will no longer be
        monitored.

        Args:
            collection_name: The name of the geofence collection to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_geofence_collection(collection_name, request_options=request_options)
        )

    async def describe_geofence_collection(
        self, collection_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeGeofenceCollectionResponse:
        """Retrieves the geofence collection details.

        Args:
            collection_name: The name of the geofence collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_geofence_collection(collection_name, request_options=request_options)
        )

    async def list_geofence_collections(
        self,
        *,
        body: GeofencingV0ListCollectionsRequest | GeofencingV0ListCollectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGeofenceCollectionsResponse:
        """Lists geofence collections in your Amazon Web Services account.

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
        return unwrap(
            await self._with_raw_response.list_geofence_collections(body=body, request_options=request_options)
        )

    async def update_geofence_collection(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsRequestUpdateGeofenceCollection
            | GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGeofenceCollectionResponse:
        """Updates the specified properties of a given geofence collection.

        Args:
            collection_name: The name of the geofence collection to update.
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
            await self._with_raw_response.update_geofence_collection(
                collection_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGeofencingWithRawResponse:
        return self._with_raw_response


class GeofencingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_geofence_collection(
        self,
        *,
        body: GeofencingV0CollectionsRequest | GeofencingV0CollectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGeofenceCollectionResponse, CreateGeofenceCollectionErrorBody]:
        """Creates a geofence collection, which manages and stores geofences.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GeofencingV0CollectionsRequest | GeofencingV0CollectionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGeofenceCollectionResponse],
            error_mapper=create_geofence_collection_error_mapper,
            request_options=request_options,
        )

    def delete_geofence_collection(
        self, collection_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGeofenceCollectionErrorBody]:
        """Deletes a geofence collection from your Amazon Web Services account. This operation deletes the resource
        permanently. If the geofence collection is the target of a tracker resource, the devices will no longer be
        monitored.

        Args:
            collection_name: The name of the geofence collection to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_geofence_collection_error_mapper,
            request_options=request_options,
        )

    def describe_geofence_collection(
        self, collection_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeGeofenceCollectionResponse, DescribeGeofenceCollectionErrorBody]:
        """Retrieves the geofence collection details.

        Args:
            collection_name: The name of the geofence collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}"),
            path_params=[param[str]("CollectionName", collection_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeGeofenceCollectionResponse],
            error_mapper=describe_geofence_collection_error_mapper,
            request_options=request_options,
        )

    def list_geofence_collections(
        self,
        *,
        body: GeofencingV0ListCollectionsRequest | GeofencingV0ListCollectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGeofenceCollectionsResponse, ListGeofenceCollectionsErrorBody]:
        """Lists geofence collections in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/list-collections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GeofencingV0ListCollectionsRequest | GeofencingV0ListCollectionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGeofenceCollectionsResponse],
            error_mapper=list_geofence_collections_error_mapper,
            request_options=request_options,
        )

    def update_geofence_collection(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsRequestUpdateGeofenceCollection
            | GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGeofenceCollectionResponse, UpdateGeofenceCollectionErrorBody]:
        """Updates the specified properties of a given geofence collection.

        Args:
            collection_name: The name of the geofence collection to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GeofencingV0CollectionsRequestUpdateGeofenceCollection
                    | GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGeofenceCollectionResponse],
            error_mapper=update_geofence_collection_error_mapper,
            request_options=request_options,
        )


class AsyncGeofencingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_geofence_collection(
        self,
        *,
        body: GeofencingV0CollectionsRequest | GeofencingV0CollectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGeofenceCollectionResponse, CreateGeofenceCollectionErrorBody]:
        """Creates a geofence collection, which manages and stores geofences.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GeofencingV0CollectionsRequest | GeofencingV0CollectionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGeofenceCollectionResponse],
            error_mapper=create_geofence_collection_error_mapper,
            request_options=request_options,
        )

    async def delete_geofence_collection(
        self, collection_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGeofenceCollectionErrorBody]:
        """Deletes a geofence collection from your Amazon Web Services account. This operation deletes the resource
        permanently. If the geofence collection is the target of a tracker resource, the devices will no longer be
        monitored.

        Args:
            collection_name: The name of the geofence collection to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_geofence_collection_error_mapper,
            request_options=request_options,
        )

    async def describe_geofence_collection(
        self, collection_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeGeofenceCollectionResponse, DescribeGeofenceCollectionErrorBody]:
        """Retrieves the geofence collection details.

        Args:
            collection_name: The name of the geofence collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}"),
            path_params=[param[str]("CollectionName", collection_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeGeofenceCollectionResponse],
            error_mapper=describe_geofence_collection_error_mapper,
            request_options=request_options,
        )

    async def list_geofence_collections(
        self,
        *,
        body: GeofencingV0ListCollectionsRequest | GeofencingV0ListCollectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGeofenceCollectionsResponse, ListGeofenceCollectionsErrorBody]:
        """Lists geofence collections in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/list-collections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GeofencingV0ListCollectionsRequest | GeofencingV0ListCollectionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGeofenceCollectionsResponse],
            error_mapper=list_geofence_collections_error_mapper,
            request_options=request_options,
        )

    async def update_geofence_collection(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsRequestUpdateGeofenceCollection
            | GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGeofenceCollectionResponse, UpdateGeofenceCollectionErrorBody]:
        """Updates the specified properties of a given geofence collection.

        Args:
            collection_name: The name of the geofence collection to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GeofencingV0CollectionsRequestUpdateGeofenceCollection
                    | GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGeofenceCollectionResponse],
            error_mapper=update_geofence_collection_error_mapper,
            request_options=request_options,
        )
