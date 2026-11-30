# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ... import _legacy_response
from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import to_streamed_response_wrapper, async_to_streamed_response_wrapper
from ..._base_client import make_request_options
from ...types.financial_accounts import credit_configuration_update_params
from ...types.financial_accounts.financial_account_credit_config import FinancialAccountCreditConfig

__all__ = ["CreditConfiguration", "AsyncCreditConfiguration"]


class CreditConfiguration(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CreditConfigurationWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/lithic-com/lithic-python#accessing-raw-response-data-eg-headers
        """
        return CreditConfigurationWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CreditConfigurationWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/lithic-com/lithic-python#with_streaming_response
        """
        return CreditConfigurationWithStreamingResponse(self)

    def retrieve(
        self,
        financial_account_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FinancialAccountCreditConfig:
        """
        Get an Account's credit configuration

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not financial_account_token:
            raise ValueError(
                f"Expected a non-empty value for `financial_account_token` but received {financial_account_token!r}"
            )
        return self._get(
            path_template(
                "/v1/financial_accounts/{financial_account_token}/credit_configuration",
                financial_account_token=financial_account_token,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FinancialAccountCreditConfig,
        )

    def update(
        self,
        financial_account_token: str,
        *,
        auto_collection_configuration: credit_configuration_update_params.AutoCollectionConfiguration | Omit = omit,
        credit_limit: int | Omit = omit,
        credit_product_token: str | Omit = omit,
        external_bank_account_token: str | Omit = omit,
        tier: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FinancialAccountCreditConfig:
        """Update an account's credit configuration.

        A credit product can only be attached
        while the financial account is in the `PENDING` state; once a credit product has
        been assigned the account transitions to `OPEN` and `credit_product_token` can
        no longer be changed

        Args:
          credit_product_token: Globally unique identifier for the credit product. This can only be set while
              the financial account is in the `PENDING` state. Because assigning a credit
              product transitions the account to `OPEN`, a credit product can be attached only
              once; updating it on an account in any other state returns a `403`

          tier: Tier to assign to a financial account

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not financial_account_token:
            raise ValueError(
                f"Expected a non-empty value for `financial_account_token` but received {financial_account_token!r}"
            )
        return self._patch(
            path_template(
                "/v1/financial_accounts/{financial_account_token}/credit_configuration",
                financial_account_token=financial_account_token,
            ),
            body=maybe_transform(
                {
                    "auto_collection_configuration": auto_collection_configuration,
                    "credit_limit": credit_limit,
                    "credit_product_token": credit_product_token,
                    "external_bank_account_token": external_bank_account_token,
                    "tier": tier,
                },
                credit_configuration_update_params.CreditConfigurationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FinancialAccountCreditConfig,
        )


class AsyncCreditConfiguration(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCreditConfigurationWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/lithic-com/lithic-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCreditConfigurationWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCreditConfigurationWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/lithic-com/lithic-python#with_streaming_response
        """
        return AsyncCreditConfigurationWithStreamingResponse(self)

    async def retrieve(
        self,
        financial_account_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FinancialAccountCreditConfig:
        """
        Get an Account's credit configuration

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not financial_account_token:
            raise ValueError(
                f"Expected a non-empty value for `financial_account_token` but received {financial_account_token!r}"
            )
        return await self._get(
            path_template(
                "/v1/financial_accounts/{financial_account_token}/credit_configuration",
                financial_account_token=financial_account_token,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FinancialAccountCreditConfig,
        )

    async def update(
        self,
        financial_account_token: str,
        *,
        auto_collection_configuration: credit_configuration_update_params.AutoCollectionConfiguration | Omit = omit,
        credit_limit: int | Omit = omit,
        credit_product_token: str | Omit = omit,
        external_bank_account_token: str | Omit = omit,
        tier: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FinancialAccountCreditConfig:
        """Update an account's credit configuration.

        A credit product can only be attached
        while the financial account is in the `PENDING` state; once a credit product has
        been assigned the account transitions to `OPEN` and `credit_product_token` can
        no longer be changed

        Args:
          credit_product_token: Globally unique identifier for the credit product. This can only be set while
              the financial account is in the `PENDING` state. Because assigning a credit
              product transitions the account to `OPEN`, a credit product can be attached only
              once; updating it on an account in any other state returns a `403`

          tier: Tier to assign to a financial account

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not financial_account_token:
            raise ValueError(
                f"Expected a non-empty value for `financial_account_token` but received {financial_account_token!r}"
            )
        return await self._patch(
            path_template(
                "/v1/financial_accounts/{financial_account_token}/credit_configuration",
                financial_account_token=financial_account_token,
            ),
            body=await async_maybe_transform(
                {
                    "auto_collection_configuration": auto_collection_configuration,
                    "credit_limit": credit_limit,
                    "credit_product_token": credit_product_token,
                    "external_bank_account_token": external_bank_account_token,
                    "tier": tier,
                },
                credit_configuration_update_params.CreditConfigurationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FinancialAccountCreditConfig,
        )


class CreditConfigurationWithRawResponse:
    def __init__(self, credit_configuration: CreditConfiguration) -> None:
        self._credit_configuration = credit_configuration

        self.retrieve = _legacy_response.to_raw_response_wrapper(
            credit_configuration.retrieve,
        )
        self.update = _legacy_response.to_raw_response_wrapper(
            credit_configuration.update,
        )


class AsyncCreditConfigurationWithRawResponse:
    def __init__(self, credit_configuration: AsyncCreditConfiguration) -> None:
        self._credit_configuration = credit_configuration

        self.retrieve = _legacy_response.async_to_raw_response_wrapper(
            credit_configuration.retrieve,
        )
        self.update = _legacy_response.async_to_raw_response_wrapper(
            credit_configuration.update,
        )


class CreditConfigurationWithStreamingResponse:
    def __init__(self, credit_configuration: CreditConfiguration) -> None:
        self._credit_configuration = credit_configuration

        self.retrieve = to_streamed_response_wrapper(
            credit_configuration.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            credit_configuration.update,
        )


class AsyncCreditConfigurationWithStreamingResponse:
    def __init__(self, credit_configuration: AsyncCreditConfiguration) -> None:
        self._credit_configuration = credit_configuration

        self.retrieve = async_to_streamed_response_wrapper(
            credit_configuration.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            credit_configuration.update,
        )
