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
from ..errors.calculate_routes_error import CalculateRoutesErrorBody, calculate_routes_error_mapper
from ..errors.create_route_calculator_error import CreateRouteCalculatorErrorBody, create_route_calculator_error_mapper
from ..errors.delete_route_calculator_error import DeleteRouteCalculatorErrorBody, delete_route_calculator_error_mapper
from ..errors.describe_route_calculator_error import (
    DescribeRouteCalculatorErrorBody,
    describe_route_calculator_error_mapper,
)
from ..errors.list_route_calculators_error import ListRouteCalculatorsErrorBody, list_route_calculators_error_mapper
from ..errors.update_route_calculator_error import UpdateRouteCalculatorErrorBody, update_route_calculator_error_mapper
from ..models.calculate_routes_response import CalculateRoutesResponse
from ..models.create_route_calculator_response import CreateRouteCalculatorResponse
from ..models.describe_route_calculator_response import DescribeRouteCalculatorResponse
from ..models.list_route_calculators_response import ListRouteCalculatorsResponse
from ..models.routes_v0_calculators_request import RoutesV0CalculatorsRequest, RoutesV0CalculatorsRequestDict
from ..models.routes_v0_calculators_request_update_route_calculator import (
    RoutesV0CalculatorsRequestUpdateRouteCalculator,
    RoutesV0CalculatorsRequestUpdateRouteCalculatorDict,
)
from ..models.routes_v0_list_calculators_request import (
    RoutesV0ListCalculatorsRequest,
    RoutesV0ListCalculatorsRequestDict,
)
from ..models.update_route_calculator_response import UpdateRouteCalculatorResponse
from ..models.v2_routes_request import V2RoutesRequest, V2RoutesRequestDict
from ..server.server import Server


class Routes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RoutesWithRawResponse(client, server, auth)

    def calculate_routes(
        self,
        *,
        key: str | None = None,
        body: V2RoutesRequest | V2RoutesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CalculateRoutesResponse:
        """CalculateRoutes computes routes given the following required parameters: Origin and Destination. For more
        information, see Calculate routes in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.calculate_routes(key=key, body=body, request_options=request_options))

    def create_route_calculator(
        self,
        *,
        body: RoutesV0CalculatorsRequest | RoutesV0CalculatorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRouteCalculatorResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. CreateRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Creates a route calculator
        resource in your Amazon Web Services account. You can send requests to a route calculator resource to estimate
        travel time, distance, and get directions. A route calculator sources traffic and road network data from your
        chosen data provider. If your application is tracking or routing assets you use in your business, such as deliv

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
        return unwrap(self._with_raw_response.create_route_calculator(body=body, request_options=request_options))

    def delete_route_calculator(
        self, calculator_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. DeleteRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Deletes a route calculator
        resource from your Amazon Web Services account. This operation deletes the resource permanently.

        Args:
            calculator_name: The name of the route calculator resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_route_calculator(calculator_name, request_options=request_options))

    def describe_route_calculator(
        self, calculator_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeRouteCalculatorResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. DescribeRouteCalculator is part of a previous Amazon Location
        Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). The Routes API version 2 has a simplified interface that can be used without creating or managing
        route calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note
        that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet
        fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start
        your version 2 API journey with the Routes V2 API Reference or the Developer Guide. Retrieves the route
        calculator resource details.

        Args:
            calculator_name: The name of the route calculator resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_route_calculator(calculator_name, request_options=request_options)
        )

    def list_route_calculators(
        self,
        *,
        body: RoutesV0ListCalculatorsRequest | RoutesV0ListCalculatorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRouteCalculatorsResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. ListRouteCalculators is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Lists route calculator resources
        in your Amazon Web Services account.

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
        return unwrap(self._with_raw_response.list_route_calculators(body=body, request_options=request_options))

    def update_route_calculator(
        self,
        calculator_name: str,
        *,
        body: (
            RoutesV0CalculatorsRequestUpdateRouteCalculator | RoutesV0CalculatorsRequestUpdateRouteCalculatorDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRouteCalculatorResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. UpdateRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Updates the specified properties
        for a given route calculator resource.

        Args:
            calculator_name: The name of the route calculator resource to update.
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
            self._with_raw_response.update_route_calculator(calculator_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RoutesWithRawResponse:
        return self._with_raw_response


class AsyncRoutes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRoutesWithRawResponse(client, server, auth)

    async def calculate_routes(
        self,
        *,
        key: str | None = None,
        body: V2RoutesRequest | V2RoutesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CalculateRoutesResponse:
        """CalculateRoutes computes routes given the following required parameters: Origin and Destination. For more
        information, see Calculate routes in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.calculate_routes(key=key, body=body, request_options=request_options)
        )

    async def create_route_calculator(
        self,
        *,
        body: RoutesV0CalculatorsRequest | RoutesV0CalculatorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRouteCalculatorResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. CreateRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Creates a route calculator
        resource in your Amazon Web Services account. You can send requests to a route calculator resource to estimate
        travel time, distance, and get directions. A route calculator sources traffic and road network data from your
        chosen data provider. If your application is tracking or routing assets you use in your business, such as deliv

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
        return unwrap(await self._with_raw_response.create_route_calculator(body=body, request_options=request_options))

    async def delete_route_calculator(
        self, calculator_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. DeleteRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Deletes a route calculator
        resource from your Amazon Web Services account. This operation deletes the resource permanently.

        Args:
            calculator_name: The name of the route calculator resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_route_calculator(calculator_name, request_options=request_options)
        )

    async def describe_route_calculator(
        self, calculator_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeRouteCalculatorResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. DescribeRouteCalculator is part of a previous Amazon Location
        Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). The Routes API version 2 has a simplified interface that can be used without creating or managing
        route calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note
        that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet
        fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start
        your version 2 API journey with the Routes V2 API Reference or the Developer Guide. Retrieves the route
        calculator resource details.

        Args:
            calculator_name: The name of the route calculator resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_route_calculator(calculator_name, request_options=request_options)
        )

    async def list_route_calculators(
        self,
        *,
        body: RoutesV0ListCalculatorsRequest | RoutesV0ListCalculatorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRouteCalculatorsResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. ListRouteCalculators is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Lists route calculator resources
        in your Amazon Web Services account.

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
        return unwrap(await self._with_raw_response.list_route_calculators(body=body, request_options=request_options))

    async def update_route_calculator(
        self,
        calculator_name: str,
        *,
        body: (
            RoutesV0CalculatorsRequestUpdateRouteCalculator | RoutesV0CalculatorsRequestUpdateRouteCalculatorDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRouteCalculatorResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. UpdateRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Updates the specified properties
        for a given route calculator resource.

        Args:
            calculator_name: The name of the route calculator resource to update.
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
            await self._with_raw_response.update_route_calculator(
                calculator_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRoutesWithRawResponse:
        return self._with_raw_response


class RoutesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def calculate_routes(
        self,
        *,
        key: str | None = None,
        body: V2RoutesRequest | V2RoutesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CalculateRoutesResponse, CalculateRoutesErrorBody]:
        """CalculateRoutes computes routes given the following required parameters: Origin and Destination. For more
        information, see Calculate routes in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/v2/routes"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2RoutesRequest | V2RoutesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CalculateRoutesResponse],
            error_mapper=calculate_routes_error_mapper,
            request_options=request_options,
        )

    def create_route_calculator(
        self,
        *,
        body: RoutesV0CalculatorsRequest | RoutesV0CalculatorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRouteCalculatorResponse, CreateRouteCalculatorErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. CreateRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Creates a route calculator
        resource in your Amazon Web Services account. You can send requests to a route calculator resource to estimate
        travel time, distance, and get directions. A route calculator sources traffic and road network data from your
        chosen data provider. If your application is tracking or routing assets you use in your business, such as deliv

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routes/v0/calculators"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutesV0CalculatorsRequest | RoutesV0CalculatorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRouteCalculatorResponse],
            error_mapper=create_route_calculator_error_mapper,
            request_options=request_options,
        )

    def delete_route_calculator(
        self, calculator_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRouteCalculatorErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. DeleteRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Deletes a route calculator
        resource from your Amazon Web Services account. This operation deletes the resource permanently.

        Args:
            calculator_name: The name of the route calculator resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/routes/v0/calculators/{CalculatorName}"),
            path_params=[param[str]("CalculatorName", calculator_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_route_calculator_error_mapper,
            request_options=request_options,
        )

    def describe_route_calculator(
        self, calculator_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeRouteCalculatorResponse, DescribeRouteCalculatorErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. DescribeRouteCalculator is part of a previous Amazon Location
        Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). The Routes API version 2 has a simplified interface that can be used without creating or managing
        route calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note
        that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet
        fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start
        your version 2 API journey with the Routes V2 API Reference or the Developer Guide. Retrieves the route
        calculator resource details.

        Args:
            calculator_name: The name of the route calculator resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/routes/v0/calculators/{CalculatorName}"),
            path_params=[param[str]("CalculatorName", calculator_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeRouteCalculatorResponse],
            error_mapper=describe_route_calculator_error_mapper,
            request_options=request_options,
        )

    def list_route_calculators(
        self,
        *,
        body: RoutesV0ListCalculatorsRequest | RoutesV0ListCalculatorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRouteCalculatorsResponse, ListRouteCalculatorsErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. ListRouteCalculators is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Lists route calculator resources
        in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routes/v0/list-calculators"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutesV0ListCalculatorsRequest | RoutesV0ListCalculatorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRouteCalculatorsResponse],
            error_mapper=list_route_calculators_error_mapper,
            request_options=request_options,
        )

    def update_route_calculator(
        self,
        calculator_name: str,
        *,
        body: (
            RoutesV0CalculatorsRequestUpdateRouteCalculator | RoutesV0CalculatorsRequestUpdateRouteCalculatorDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRouteCalculatorResponse, UpdateRouteCalculatorErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. UpdateRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Updates the specified properties
        for a given route calculator resource.

        Args:
            calculator_name: The name of the route calculator resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/routes/v0/calculators/{CalculatorName}"),
            path_params=[param[str]("CalculatorName", calculator_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RoutesV0CalculatorsRequestUpdateRouteCalculator
                    | RoutesV0CalculatorsRequestUpdateRouteCalculatorDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRouteCalculatorResponse],
            error_mapper=update_route_calculator_error_mapper,
            request_options=request_options,
        )


class AsyncRoutesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def calculate_routes(
        self,
        *,
        key: str | None = None,
        body: V2RoutesRequest | V2RoutesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CalculateRoutesResponse, CalculateRoutesErrorBody]:
        """CalculateRoutes computes routes given the following required parameters: Origin and Destination. For more
        information, see Calculate routes in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/v2/routes"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2RoutesRequest | V2RoutesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CalculateRoutesResponse],
            error_mapper=calculate_routes_error_mapper,
            request_options=request_options,
        )

    async def create_route_calculator(
        self,
        *,
        body: RoutesV0CalculatorsRequest | RoutesV0CalculatorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRouteCalculatorResponse, CreateRouteCalculatorErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. CreateRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Creates a route calculator
        resource in your Amazon Web Services account. You can send requests to a route calculator resource to estimate
        travel time, distance, and get directions. A route calculator sources traffic and road network data from your
        chosen data provider. If your application is tracking or routing assets you use in your business, such as deliv

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routes/v0/calculators"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutesV0CalculatorsRequest | RoutesV0CalculatorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRouteCalculatorResponse],
            error_mapper=create_route_calculator_error_mapper,
            request_options=request_options,
        )

    async def delete_route_calculator(
        self, calculator_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRouteCalculatorErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. DeleteRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Deletes a route calculator
        resource from your Amazon Web Services account. This operation deletes the resource permanently.

        Args:
            calculator_name: The name of the route calculator resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/routes/v0/calculators/{CalculatorName}"),
            path_params=[param[str]("CalculatorName", calculator_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_route_calculator_error_mapper,
            request_options=request_options,
        )

    async def describe_route_calculator(
        self, calculator_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeRouteCalculatorResponse, DescribeRouteCalculatorErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. DescribeRouteCalculator is part of a previous Amazon Location
        Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). The Routes API version 2 has a simplified interface that can be used without creating or managing
        route calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note
        that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet
        fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start
        your version 2 API journey with the Routes V2 API Reference or the Developer Guide. Retrieves the route
        calculator resource details.

        Args:
            calculator_name: The name of the route calculator resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/routes/v0/calculators/{CalculatorName}"),
            path_params=[param[str]("CalculatorName", calculator_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeRouteCalculatorResponse],
            error_mapper=describe_route_calculator_error_mapper,
            request_options=request_options,
        )

    async def list_route_calculators(
        self,
        *,
        body: RoutesV0ListCalculatorsRequest | RoutesV0ListCalculatorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRouteCalculatorsResponse, ListRouteCalculatorsErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. ListRouteCalculators is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Lists route calculator resources
        in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routes/v0/list-calculators"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutesV0ListCalculatorsRequest | RoutesV0ListCalculatorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRouteCalculatorsResponse],
            error_mapper=list_route_calculators_error_mapper,
            request_options=request_options,
        )

    async def update_route_calculator(
        self,
        calculator_name: str,
        *,
        body: (
            RoutesV0CalculatorsRequestUpdateRouteCalculator | RoutesV0CalculatorsRequestUpdateRouteCalculatorDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRouteCalculatorResponse, UpdateRouteCalculatorErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Routes API V2 unless you require Grab data. UpdateRouteCalculator is part of a previous Amazon Location Service
        Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Routes API version 2 has a simplified interface that can be used without creating or managing route
        calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully
        supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Routes V2 API Reference or the Developer Guide. Updates the specified properties
        for a given route calculator resource.

        Args:
            calculator_name: The name of the route calculator resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/routes/v0/calculators/{CalculatorName}"),
            path_params=[param[str]("CalculatorName", calculator_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RoutesV0CalculatorsRequestUpdateRouteCalculator
                    | RoutesV0CalculatorsRequestUpdateRouteCalculatorDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRouteCalculatorResponse],
            error_mapper=update_route_calculator_error_mapper,
            request_options=request_options,
        )
