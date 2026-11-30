# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import date, datetime
from typing_extensions import Literal

import httpx

from .. import _legacy_response
from ..types import (
    external_payment_list_params,
    external_payment_cancel_params,
    external_payment_create_params,
    external_payment_settle_params,
    external_payment_release_params,
    external_payment_reverse_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import to_streamed_response_wrapper, async_to_streamed_response_wrapper
from ..pagination import SyncCursorPage, AsyncCursorPage
from .._base_client import AsyncPaginator, make_request_options
from ..types.external_payment import ExternalPayment

__all__ = ["ExternalPayments", "AsyncExternalPayments"]


class ExternalPayments(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ExternalPaymentsWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/lithic-com/lithic-python#accessing-raw-response-data-eg-headers
        """
        return ExternalPaymentsWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ExternalPaymentsWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/lithic-com/lithic-python#with_streaming_response
        """
        return ExternalPaymentsWithStreamingResponse(self)

    def create(
        self,
        *,
        amount: int,
        category: Literal[
            "EXTERNAL_WIRE",
            "EXTERNAL_ACH",
            "EXTERNAL_CHECK",
            "EXTERNAL_FEDNOW",
            "EXTERNAL_RTP",
            "EXTERNAL_STABLECOIN",
            "EXTERNAL_TRANSFER",
        ],
        effective_date: Union[str, date],
        financial_account_token: str,
        payment_type: Literal["DEPOSIT", "WITHDRAWAL"],
        token: str | Omit = omit,
        memo: str | Omit = omit,
        progress_to: Literal["SETTLED", "RELEASED"] | Omit = omit,
        user_defined_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ExternalPayment:
        """
        Create external payment

        Args:
          token: Customer-provided token that will serve as an idempotency token. This token will
              become the transaction token.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/v1/external_payments",
            body=maybe_transform(
                {
                    "amount": amount,
                    "category": category,
                    "effective_date": effective_date,
                    "financial_account_token": financial_account_token,
                    "payment_type": payment_type,
                    "token": token,
                    "memo": memo,
                    "progress_to": progress_to,
                    "user_defined_id": user_defined_id,
                },
                external_payment_create_params.ExternalPaymentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ExternalPayment,
        )

    def retrieve(
        self,
        external_payment_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExternalPayment:
        """
        Get external payment

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not external_payment_token:
            raise ValueError(
                f"Expected a non-empty value for `external_payment_token` but received {external_payment_token!r}"
            )
        return self._get(
            path_template(
                "/v1/external_payments/{external_payment_token}", external_payment_token=external_payment_token
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExternalPayment,
        )

    def list(
        self,
        *,
        begin: Union[str, datetime] | Omit = omit,
        business_account_token: str | Omit = omit,
        category: Literal[
            "EXTERNAL_WIRE",
            "EXTERNAL_ACH",
            "EXTERNAL_CHECK",
            "EXTERNAL_FEDNOW",
            "EXTERNAL_RTP",
            "EXTERNAL_STABLECOIN",
            "EXTERNAL_TRANSFER",
        ]
        | Omit = omit,
        end: Union[str, datetime] | Omit = omit,
        ending_before: str | Omit = omit,
        financial_account_token: str | Omit = omit,
        page_size: int | Omit = omit,
        result: Literal["APPROVED", "DECLINED"] | Omit = omit,
        starting_after: str | Omit = omit,
        status: Literal["PENDING", "SETTLED", "DECLINED", "REVERSED", "CANCELED", "RETURNED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[ExternalPayment]:
        """List external payments

        Args:
          begin: Date string in RFC 3339 format.

        Only entries created on or after the specified
              time will be included. UTC time zone.

          category: The external rail the funds moved on

          end: Date string in RFC 3339 format. Only entries created before the specified time
              will be included. UTC time zone.

          ending_before: A cursor representing an item's token before which a page of results should end.
              Used to retrieve the previous page of results before this item.

          financial_account_token: Globally unique identifier for the financial account or card that will send the
              funds. Accepted type dependent on the program's use case.

          page_size: Page size (for pagination).

          result: External Payment result to be returned.

          starting_after: A cursor representing an item's token after which a page of results should
              begin. Used to retrieve the next page of results after this item.

          status: Book transfer status to be returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/external_payments",
            page=SyncCursorPage[ExternalPayment],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "begin": begin,
                        "business_account_token": business_account_token,
                        "category": category,
                        "end": end,
                        "ending_before": ending_before,
                        "financial_account_token": financial_account_token,
                        "page_size": page_size,
                        "result": result,
                        "starting_after": starting_after,
                        "status": status,
                    },
                    external_payment_list_params.ExternalPaymentListParams,
                ),
            ),
            model=ExternalPayment,
        )

    def cancel(
        self,
        external_payment_token: str,
        *,
        effective_date: Union[str, date],
        memo: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ExternalPayment:
        """
        Cancel external payment

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not external_payment_token:
            raise ValueError(
                f"Expected a non-empty value for `external_payment_token` but received {external_payment_token!r}"
            )
        return self._post(
            path_template(
                "/v1/external_payments/{external_payment_token}/cancel", external_payment_token=external_payment_token
            ),
            body=maybe_transform(
                {
                    "effective_date": effective_date,
                    "memo": memo,
                },
                external_payment_cancel_params.ExternalPaymentCancelParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ExternalPayment,
        )

    def release(
        self,
        external_payment_token: str,
        *,
        effective_date: Union[str, date],
        memo: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ExternalPayment:
        """
        Release external payment

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not external_payment_token:
            raise ValueError(
                f"Expected a non-empty value for `external_payment_token` but received {external_payment_token!r}"
            )
        return self._post(
            path_template(
                "/v1/external_payments/{external_payment_token}/release", external_payment_token=external_payment_token
            ),
            body=maybe_transform(
                {
                    "effective_date": effective_date,
                    "memo": memo,
                },
                external_payment_release_params.ExternalPaymentReleaseParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ExternalPayment,
        )

    def reverse(
        self,
        external_payment_token: str,
        *,
        effective_date: Union[str, date],
        memo: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ExternalPayment:
        """
        Reverse external payment

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not external_payment_token:
            raise ValueError(
                f"Expected a non-empty value for `external_payment_token` but received {external_payment_token!r}"
            )
        return self._post(
            path_template(
                "/v1/external_payments/{external_payment_token}/reverse", external_payment_token=external_payment_token
            ),
            body=maybe_transform(
                {
                    "effective_date": effective_date,
                    "memo": memo,
                },
                external_payment_reverse_params.ExternalPaymentReverseParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ExternalPayment,
        )

    def settle(
        self,
        external_payment_token: str,
        *,
        effective_date: Union[str, date],
        memo: str | Omit = omit,
        progress_to: Literal["SETTLED", "RELEASED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ExternalPayment:
        """
        Settle external payment

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not external_payment_token:
            raise ValueError(
                f"Expected a non-empty value for `external_payment_token` but received {external_payment_token!r}"
            )
        return self._post(
            path_template(
                "/v1/external_payments/{external_payment_token}/settle", external_payment_token=external_payment_token
            ),
            body=maybe_transform(
                {
                    "effective_date": effective_date,
                    "memo": memo,
                    "progress_to": progress_to,
                },
                external_payment_settle_params.ExternalPaymentSettleParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ExternalPayment,
        )


class AsyncExternalPayments(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncExternalPaymentsWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/lithic-com/lithic-python#accessing-raw-response-data-eg-headers
        """
        return AsyncExternalPaymentsWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncExternalPaymentsWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/lithic-com/lithic-python#with_streaming_response
        """
        return AsyncExternalPaymentsWithStreamingResponse(self)

    async def create(
        self,
        *,
        amount: int,
        category: Literal[
            "EXTERNAL_WIRE",
            "EXTERNAL_ACH",
            "EXTERNAL_CHECK",
            "EXTERNAL_FEDNOW",
            "EXTERNAL_RTP",
            "EXTERNAL_STABLECOIN",
            "EXTERNAL_TRANSFER",
        ],
        effective_date: Union[str, date],
        financial_account_token: str,
        payment_type: Literal["DEPOSIT", "WITHDRAWAL"],
        token: str | Omit = omit,
        memo: str | Omit = omit,
        progress_to: Literal["SETTLED", "RELEASED"] | Omit = omit,
        user_defined_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ExternalPayment:
        """
        Create external payment

        Args:
          token: Customer-provided token that will serve as an idempotency token. This token will
              become the transaction token.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/v1/external_payments",
            body=await async_maybe_transform(
                {
                    "amount": amount,
                    "category": category,
                    "effective_date": effective_date,
                    "financial_account_token": financial_account_token,
                    "payment_type": payment_type,
                    "token": token,
                    "memo": memo,
                    "progress_to": progress_to,
                    "user_defined_id": user_defined_id,
                },
                external_payment_create_params.ExternalPaymentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ExternalPayment,
        )

    async def retrieve(
        self,
        external_payment_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExternalPayment:
        """
        Get external payment

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not external_payment_token:
            raise ValueError(
                f"Expected a non-empty value for `external_payment_token` but received {external_payment_token!r}"
            )
        return await self._get(
            path_template(
                "/v1/external_payments/{external_payment_token}", external_payment_token=external_payment_token
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExternalPayment,
        )

    def list(
        self,
        *,
        begin: Union[str, datetime] | Omit = omit,
        business_account_token: str | Omit = omit,
        category: Literal[
            "EXTERNAL_WIRE",
            "EXTERNAL_ACH",
            "EXTERNAL_CHECK",
            "EXTERNAL_FEDNOW",
            "EXTERNAL_RTP",
            "EXTERNAL_STABLECOIN",
            "EXTERNAL_TRANSFER",
        ]
        | Omit = omit,
        end: Union[str, datetime] | Omit = omit,
        ending_before: str | Omit = omit,
        financial_account_token: str | Omit = omit,
        page_size: int | Omit = omit,
        result: Literal["APPROVED", "DECLINED"] | Omit = omit,
        starting_after: str | Omit = omit,
        status: Literal["PENDING", "SETTLED", "DECLINED", "REVERSED", "CANCELED", "RETURNED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ExternalPayment, AsyncCursorPage[ExternalPayment]]:
        """List external payments

        Args:
          begin: Date string in RFC 3339 format.

        Only entries created on or after the specified
              time will be included. UTC time zone.

          category: The external rail the funds moved on

          end: Date string in RFC 3339 format. Only entries created before the specified time
              will be included. UTC time zone.

          ending_before: A cursor representing an item's token before which a page of results should end.
              Used to retrieve the previous page of results before this item.

          financial_account_token: Globally unique identifier for the financial account or card that will send the
              funds. Accepted type dependent on the program's use case.

          page_size: Page size (for pagination).

          result: External Payment result to be returned.

          starting_after: A cursor representing an item's token after which a page of results should
              begin. Used to retrieve the next page of results after this item.

          status: Book transfer status to be returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/external_payments",
            page=AsyncCursorPage[ExternalPayment],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "begin": begin,
                        "business_account_token": business_account_token,
                        "category": category,
                        "end": end,
                        "ending_before": ending_before,
                        "financial_account_token": financial_account_token,
                        "page_size": page_size,
                        "result": result,
                        "starting_after": starting_after,
                        "status": status,
                    },
                    external_payment_list_params.ExternalPaymentListParams,
                ),
            ),
            model=ExternalPayment,
        )

    async def cancel(
        self,
        external_payment_token: str,
        *,
        effective_date: Union[str, date],
        memo: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ExternalPayment:
        """
        Cancel external payment

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not external_payment_token:
            raise ValueError(
                f"Expected a non-empty value for `external_payment_token` but received {external_payment_token!r}"
            )
        return await self._post(
            path_template(
                "/v1/external_payments/{external_payment_token}/cancel", external_payment_token=external_payment_token
            ),
            body=await async_maybe_transform(
                {
                    "effective_date": effective_date,
                    "memo": memo,
                },
                external_payment_cancel_params.ExternalPaymentCancelParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ExternalPayment,
        )

    async def release(
        self,
        external_payment_token: str,
        *,
        effective_date: Union[str, date],
        memo: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ExternalPayment:
        """
        Release external payment

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not external_payment_token:
            raise ValueError(
                f"Expected a non-empty value for `external_payment_token` but received {external_payment_token!r}"
            )
        return await self._post(
            path_template(
                "/v1/external_payments/{external_payment_token}/release", external_payment_token=external_payment_token
            ),
            body=await async_maybe_transform(
                {
                    "effective_date": effective_date,
                    "memo": memo,
                },
                external_payment_release_params.ExternalPaymentReleaseParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ExternalPayment,
        )

    async def reverse(
        self,
        external_payment_token: str,
        *,
        effective_date: Union[str, date],
        memo: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ExternalPayment:
        """
        Reverse external payment

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not external_payment_token:
            raise ValueError(
                f"Expected a non-empty value for `external_payment_token` but received {external_payment_token!r}"
            )
        return await self._post(
            path_template(
                "/v1/external_payments/{external_payment_token}/reverse", external_payment_token=external_payment_token
            ),
            body=await async_maybe_transform(
                {
                    "effective_date": effective_date,
                    "memo": memo,
                },
                external_payment_reverse_params.ExternalPaymentReverseParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ExternalPayment,
        )

    async def settle(
        self,
        external_payment_token: str,
        *,
        effective_date: Union[str, date],
        memo: str | Omit = omit,
        progress_to: Literal["SETTLED", "RELEASED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ExternalPayment:
        """
        Settle external payment

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not external_payment_token:
            raise ValueError(
                f"Expected a non-empty value for `external_payment_token` but received {external_payment_token!r}"
            )
        return await self._post(
            path_template(
                "/v1/external_payments/{external_payment_token}/settle", external_payment_token=external_payment_token
            ),
            body=await async_maybe_transform(
                {
                    "effective_date": effective_date,
                    "memo": memo,
                    "progress_to": progress_to,
                },
                external_payment_settle_params.ExternalPaymentSettleParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ExternalPayment,
        )


class ExternalPaymentsWithRawResponse:
    def __init__(self, external_payments: ExternalPayments) -> None:
        self._external_payments = external_payments

        self.create = _legacy_response.to_raw_response_wrapper(
            external_payments.create,
        )
        self.retrieve = _legacy_response.to_raw_response_wrapper(
            external_payments.retrieve,
        )
        self.list = _legacy_response.to_raw_response_wrapper(
            external_payments.list,
        )
        self.cancel = _legacy_response.to_raw_response_wrapper(
            external_payments.cancel,
        )
        self.release = _legacy_response.to_raw_response_wrapper(
            external_payments.release,
        )
        self.reverse = _legacy_response.to_raw_response_wrapper(
            external_payments.reverse,
        )
        self.settle = _legacy_response.to_raw_response_wrapper(
            external_payments.settle,
        )


class AsyncExternalPaymentsWithRawResponse:
    def __init__(self, external_payments: AsyncExternalPayments) -> None:
        self._external_payments = external_payments

        self.create = _legacy_response.async_to_raw_response_wrapper(
            external_payments.create,
        )
        self.retrieve = _legacy_response.async_to_raw_response_wrapper(
            external_payments.retrieve,
        )
        self.list = _legacy_response.async_to_raw_response_wrapper(
            external_payments.list,
        )
        self.cancel = _legacy_response.async_to_raw_response_wrapper(
            external_payments.cancel,
        )
        self.release = _legacy_response.async_to_raw_response_wrapper(
            external_payments.release,
        )
        self.reverse = _legacy_response.async_to_raw_response_wrapper(
            external_payments.reverse,
        )
        self.settle = _legacy_response.async_to_raw_response_wrapper(
            external_payments.settle,
        )


class ExternalPaymentsWithStreamingResponse:
    def __init__(self, external_payments: ExternalPayments) -> None:
        self._external_payments = external_payments

        self.create = to_streamed_response_wrapper(
            external_payments.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            external_payments.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            external_payments.list,
        )
        self.cancel = to_streamed_response_wrapper(
            external_payments.cancel,
        )
        self.release = to_streamed_response_wrapper(
            external_payments.release,
        )
        self.reverse = to_streamed_response_wrapper(
            external_payments.reverse,
        )
        self.settle = to_streamed_response_wrapper(
            external_payments.settle,
        )


class AsyncExternalPaymentsWithStreamingResponse:
    def __init__(self, external_payments: AsyncExternalPayments) -> None:
        self._external_payments = external_payments

        self.create = async_to_streamed_response_wrapper(
            external_payments.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            external_payments.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            external_payments.list,
        )
        self.cancel = async_to_streamed_response_wrapper(
            external_payments.cancel,
        )
        self.release = async_to_streamed_response_wrapper(
            external_payments.release,
        )
        self.reverse = async_to_streamed_response_wrapper(
            external_payments.reverse,
        )
        self.settle = async_to_streamed_response_wrapper(
            external_payments.settle,
        )
