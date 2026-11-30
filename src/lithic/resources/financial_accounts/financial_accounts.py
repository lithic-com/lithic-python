# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ... import _legacy_response
from ...types import (
    financial_account_list_params,
    financial_account_create_params,
    financial_account_update_params,
    financial_account_update_status_params,
    financial_account_register_account_number_params,
)
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from .balances import (
    Balances,
    AsyncBalances,
    BalancesWithRawResponse,
    AsyncBalancesWithRawResponse,
    BalancesWithStreamingResponse,
    AsyncBalancesWithStreamingResponse,
)
from ..._compat import cached_property
from .loan_tapes import (
    LoanTapes,
    AsyncLoanTapes,
    LoanTapesWithRawResponse,
    AsyncLoanTapesWithRawResponse,
    LoanTapesWithStreamingResponse,
    AsyncLoanTapesWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import to_streamed_response_wrapper, async_to_streamed_response_wrapper
from .open_to_buy import (
    OpenToBuyResource,
    AsyncOpenToBuyResource,
    OpenToBuyResourceWithRawResponse,
    AsyncOpenToBuyResourceWithRawResponse,
    OpenToBuyResourceWithStreamingResponse,
    AsyncOpenToBuyResourceWithStreamingResponse,
)
from ...pagination import SyncSinglePage, AsyncSinglePage
from ..._base_client import AsyncPaginator, make_request_options
from .credit_configuration import (
    CreditConfiguration,
    AsyncCreditConfiguration,
    CreditConfigurationWithRawResponse,
    AsyncCreditConfigurationWithRawResponse,
    CreditConfigurationWithStreamingResponse,
    AsyncCreditConfigurationWithStreamingResponse,
)
from .statements.statements import (
    Statements,
    AsyncStatements,
    StatementsWithRawResponse,
    AsyncStatementsWithRawResponse,
    StatementsWithStreamingResponse,
    AsyncStatementsWithStreamingResponse,
)
from .financial_transactions import (
    FinancialTransactions,
    AsyncFinancialTransactions,
    FinancialTransactionsWithRawResponse,
    AsyncFinancialTransactionsWithRawResponse,
    FinancialTransactionsWithStreamingResponse,
    AsyncFinancialTransactionsWithStreamingResponse,
)
from .interest_tier_schedule import (
    InterestTierScheduleResource,
    AsyncInterestTierScheduleResource,
    InterestTierScheduleResourceWithRawResponse,
    AsyncInterestTierScheduleResourceWithRawResponse,
    InterestTierScheduleResourceWithStreamingResponse,
    AsyncInterestTierScheduleResourceWithStreamingResponse,
)
from .loan_tape_configuration import (
    LoanTapeConfigurationResource,
    AsyncLoanTapeConfigurationResource,
    LoanTapeConfigurationResourceWithRawResponse,
    AsyncLoanTapeConfigurationResourceWithRawResponse,
    LoanTapeConfigurationResourceWithStreamingResponse,
    AsyncLoanTapeConfigurationResourceWithStreamingResponse,
)
from ...types.financial_account import FinancialAccount
from .installment_plans.installment_plans import (
    InstallmentPlans,
    AsyncInstallmentPlans,
    InstallmentPlansWithRawResponse,
    AsyncInstallmentPlansWithRawResponse,
    InstallmentPlansWithStreamingResponse,
    AsyncInstallmentPlansWithStreamingResponse,
)

__all__ = ["FinancialAccounts", "AsyncFinancialAccounts"]


class FinancialAccounts(SyncAPIResource):
    @cached_property
    def balances(self) -> Balances:
        return Balances(self._client)

    @cached_property
    def open_to_buy(self) -> OpenToBuyResource:
        return OpenToBuyResource(self._client)

    @cached_property
    def financial_transactions(self) -> FinancialTransactions:
        return FinancialTransactions(self._client)

    @cached_property
    def credit_configuration(self) -> CreditConfiguration:
        return CreditConfiguration(self._client)

    @cached_property
    def statements(self) -> Statements:
        return Statements(self._client)

    @cached_property
    def loan_tapes(self) -> LoanTapes:
        return LoanTapes(self._client)

    @cached_property
    def installment_plans(self) -> InstallmentPlans:
        return InstallmentPlans(self._client)

    @cached_property
    def loan_tape_configuration(self) -> LoanTapeConfigurationResource:
        return LoanTapeConfigurationResource(self._client)

    @cached_property
    def interest_tier_schedule(self) -> InterestTierScheduleResource:
        return InterestTierScheduleResource(self._client)

    @cached_property
    def with_raw_response(self) -> FinancialAccountsWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/lithic-com/lithic-python#accessing-raw-response-data-eg-headers
        """
        return FinancialAccountsWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FinancialAccountsWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/lithic-com/lithic-python#with_streaming_response
        """
        return FinancialAccountsWithStreamingResponse(self)

    def create(
        self,
        *,
        nickname: str,
        type: Literal["OPERATING"],
        account_token: str | Omit = omit,
        is_for_benefit_of: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FinancialAccount:
        """
        Create a new financial account

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/v1/financial_accounts",
            body=maybe_transform(
                {
                    "nickname": nickname,
                    "type": type,
                    "account_token": account_token,
                    "is_for_benefit_of": is_for_benefit_of,
                },
                financial_account_create_params.FinancialAccountCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FinancialAccount,
        )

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
    ) -> FinancialAccount:
        """
        Get a financial account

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
                "/v1/financial_accounts/{financial_account_token}", financial_account_token=financial_account_token
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FinancialAccount,
        )

    def update(
        self,
        financial_account_token: str,
        *,
        nickname: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FinancialAccount:
        """
        Update a financial account

        Args:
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
                "/v1/financial_accounts/{financial_account_token}", financial_account_token=financial_account_token
            ),
            body=maybe_transform({"nickname": nickname}, financial_account_update_params.FinancialAccountUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FinancialAccount,
        )

    def list(
        self,
        *,
        account_token: str | Omit = omit,
        business_account_token: str | Omit = omit,
        type: Literal["ISSUING", "OPERATING", "RESERVE", "SECURITY", "EARLY_DIRECT_DEPOSIT_FLOAT"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncSinglePage[FinancialAccount]:
        """
        Retrieve information on your financial accounts including routing and account
        number.

        Args:
          account_token: List financial accounts for a given account_token or business_account_token

          business_account_token: List financial accounts for a given business_account_token

          type: List financial accounts of a given type

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/financial_accounts",
            page=SyncSinglePage[FinancialAccount],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_token": account_token,
                        "business_account_token": business_account_token,
                        "type": type,
                    },
                    financial_account_list_params.FinancialAccountListParams,
                ),
            ),
            model=FinancialAccount,
        )

    def register_account_number(
        self,
        financial_account_token: str,
        *,
        account_number: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Register account number

        Args:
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
        return self._post(
            path_template(
                "/v1/financial_accounts/{financial_account_token}/register_account_number",
                financial_account_token=financial_account_token,
            ),
            body=maybe_transform(
                {"account_number": account_number},
                financial_account_register_account_number_params.FinancialAccountRegisterAccountNumberParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def update_status(
        self,
        financial_account_token: str,
        *,
        status: Literal["OPEN", "CLOSED", "SUSPENDED", "PENDING"],
        substatus: Optional[
            Literal[
                "CHARGED_OFF_FRAUD",
                "END_USER_REQUEST",
                "BANK_REQUEST",
                "CHARGED_OFF_DELINQUENT",
                "INTEREST_AND_FEES_PAUSED",
                "DELINQUENT",
            ]
        ],
        user_defined_status: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FinancialAccount:
        """
        Update financial account status

        Args:
          status: Status of the financial account

          substatus: Substatus for the financial account

          user_defined_status: User-defined status for the financial account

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
        return self._post(
            path_template(
                "/v1/financial_accounts/{financial_account_token}/update_status",
                financial_account_token=financial_account_token,
            ),
            body=maybe_transform(
                {
                    "status": status,
                    "substatus": substatus,
                    "user_defined_status": user_defined_status,
                },
                financial_account_update_status_params.FinancialAccountUpdateStatusParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FinancialAccount,
        )


class AsyncFinancialAccounts(AsyncAPIResource):
    @cached_property
    def balances(self) -> AsyncBalances:
        return AsyncBalances(self._client)

    @cached_property
    def open_to_buy(self) -> AsyncOpenToBuyResource:
        return AsyncOpenToBuyResource(self._client)

    @cached_property
    def financial_transactions(self) -> AsyncFinancialTransactions:
        return AsyncFinancialTransactions(self._client)

    @cached_property
    def credit_configuration(self) -> AsyncCreditConfiguration:
        return AsyncCreditConfiguration(self._client)

    @cached_property
    def statements(self) -> AsyncStatements:
        return AsyncStatements(self._client)

    @cached_property
    def loan_tapes(self) -> AsyncLoanTapes:
        return AsyncLoanTapes(self._client)

    @cached_property
    def installment_plans(self) -> AsyncInstallmentPlans:
        return AsyncInstallmentPlans(self._client)

    @cached_property
    def loan_tape_configuration(self) -> AsyncLoanTapeConfigurationResource:
        return AsyncLoanTapeConfigurationResource(self._client)

    @cached_property
    def interest_tier_schedule(self) -> AsyncInterestTierScheduleResource:
        return AsyncInterestTierScheduleResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncFinancialAccountsWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/lithic-com/lithic-python#accessing-raw-response-data-eg-headers
        """
        return AsyncFinancialAccountsWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFinancialAccountsWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/lithic-com/lithic-python#with_streaming_response
        """
        return AsyncFinancialAccountsWithStreamingResponse(self)

    async def create(
        self,
        *,
        nickname: str,
        type: Literal["OPERATING"],
        account_token: str | Omit = omit,
        is_for_benefit_of: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FinancialAccount:
        """
        Create a new financial account

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/v1/financial_accounts",
            body=await async_maybe_transform(
                {
                    "nickname": nickname,
                    "type": type,
                    "account_token": account_token,
                    "is_for_benefit_of": is_for_benefit_of,
                },
                financial_account_create_params.FinancialAccountCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FinancialAccount,
        )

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
    ) -> FinancialAccount:
        """
        Get a financial account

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
                "/v1/financial_accounts/{financial_account_token}", financial_account_token=financial_account_token
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FinancialAccount,
        )

    async def update(
        self,
        financial_account_token: str,
        *,
        nickname: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FinancialAccount:
        """
        Update a financial account

        Args:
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
                "/v1/financial_accounts/{financial_account_token}", financial_account_token=financial_account_token
            ),
            body=await async_maybe_transform(
                {"nickname": nickname}, financial_account_update_params.FinancialAccountUpdateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FinancialAccount,
        )

    def list(
        self,
        *,
        account_token: str | Omit = omit,
        business_account_token: str | Omit = omit,
        type: Literal["ISSUING", "OPERATING", "RESERVE", "SECURITY", "EARLY_DIRECT_DEPOSIT_FLOAT"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[FinancialAccount, AsyncSinglePage[FinancialAccount]]:
        """
        Retrieve information on your financial accounts including routing and account
        number.

        Args:
          account_token: List financial accounts for a given account_token or business_account_token

          business_account_token: List financial accounts for a given business_account_token

          type: List financial accounts of a given type

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/financial_accounts",
            page=AsyncSinglePage[FinancialAccount],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_token": account_token,
                        "business_account_token": business_account_token,
                        "type": type,
                    },
                    financial_account_list_params.FinancialAccountListParams,
                ),
            ),
            model=FinancialAccount,
        )

    async def register_account_number(
        self,
        financial_account_token: str,
        *,
        account_number: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Register account number

        Args:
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
        return await self._post(
            path_template(
                "/v1/financial_accounts/{financial_account_token}/register_account_number",
                financial_account_token=financial_account_token,
            ),
            body=await async_maybe_transform(
                {"account_number": account_number},
                financial_account_register_account_number_params.FinancialAccountRegisterAccountNumberParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def update_status(
        self,
        financial_account_token: str,
        *,
        status: Literal["OPEN", "CLOSED", "SUSPENDED", "PENDING"],
        substatus: Optional[
            Literal[
                "CHARGED_OFF_FRAUD",
                "END_USER_REQUEST",
                "BANK_REQUEST",
                "CHARGED_OFF_DELINQUENT",
                "INTEREST_AND_FEES_PAUSED",
                "DELINQUENT",
            ]
        ],
        user_defined_status: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FinancialAccount:
        """
        Update financial account status

        Args:
          status: Status of the financial account

          substatus: Substatus for the financial account

          user_defined_status: User-defined status for the financial account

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
        return await self._post(
            path_template(
                "/v1/financial_accounts/{financial_account_token}/update_status",
                financial_account_token=financial_account_token,
            ),
            body=await async_maybe_transform(
                {
                    "status": status,
                    "substatus": substatus,
                    "user_defined_status": user_defined_status,
                },
                financial_account_update_status_params.FinancialAccountUpdateStatusParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FinancialAccount,
        )


class FinancialAccountsWithRawResponse:
    def __init__(self, financial_accounts: FinancialAccounts) -> None:
        self._financial_accounts = financial_accounts

        self.create = _legacy_response.to_raw_response_wrapper(
            financial_accounts.create,
        )
        self.retrieve = _legacy_response.to_raw_response_wrapper(
            financial_accounts.retrieve,
        )
        self.update = _legacy_response.to_raw_response_wrapper(
            financial_accounts.update,
        )
        self.list = _legacy_response.to_raw_response_wrapper(
            financial_accounts.list,
        )
        self.register_account_number = _legacy_response.to_raw_response_wrapper(
            financial_accounts.register_account_number,
        )
        self.update_status = _legacy_response.to_raw_response_wrapper(
            financial_accounts.update_status,
        )

    @cached_property
    def balances(self) -> BalancesWithRawResponse:
        return BalancesWithRawResponse(self._financial_accounts.balances)

    @cached_property
    def open_to_buy(self) -> OpenToBuyResourceWithRawResponse:
        return OpenToBuyResourceWithRawResponse(self._financial_accounts.open_to_buy)

    @cached_property
    def financial_transactions(self) -> FinancialTransactionsWithRawResponse:
        return FinancialTransactionsWithRawResponse(self._financial_accounts.financial_transactions)

    @cached_property
    def credit_configuration(self) -> CreditConfigurationWithRawResponse:
        return CreditConfigurationWithRawResponse(self._financial_accounts.credit_configuration)

    @cached_property
    def statements(self) -> StatementsWithRawResponse:
        return StatementsWithRawResponse(self._financial_accounts.statements)

    @cached_property
    def loan_tapes(self) -> LoanTapesWithRawResponse:
        return LoanTapesWithRawResponse(self._financial_accounts.loan_tapes)

    @cached_property
    def installment_plans(self) -> InstallmentPlansWithRawResponse:
        return InstallmentPlansWithRawResponse(self._financial_accounts.installment_plans)

    @cached_property
    def loan_tape_configuration(self) -> LoanTapeConfigurationResourceWithRawResponse:
        return LoanTapeConfigurationResourceWithRawResponse(self._financial_accounts.loan_tape_configuration)

    @cached_property
    def interest_tier_schedule(self) -> InterestTierScheduleResourceWithRawResponse:
        return InterestTierScheduleResourceWithRawResponse(self._financial_accounts.interest_tier_schedule)


class AsyncFinancialAccountsWithRawResponse:
    def __init__(self, financial_accounts: AsyncFinancialAccounts) -> None:
        self._financial_accounts = financial_accounts

        self.create = _legacy_response.async_to_raw_response_wrapper(
            financial_accounts.create,
        )
        self.retrieve = _legacy_response.async_to_raw_response_wrapper(
            financial_accounts.retrieve,
        )
        self.update = _legacy_response.async_to_raw_response_wrapper(
            financial_accounts.update,
        )
        self.list = _legacy_response.async_to_raw_response_wrapper(
            financial_accounts.list,
        )
        self.register_account_number = _legacy_response.async_to_raw_response_wrapper(
            financial_accounts.register_account_number,
        )
        self.update_status = _legacy_response.async_to_raw_response_wrapper(
            financial_accounts.update_status,
        )

    @cached_property
    def balances(self) -> AsyncBalancesWithRawResponse:
        return AsyncBalancesWithRawResponse(self._financial_accounts.balances)

    @cached_property
    def open_to_buy(self) -> AsyncOpenToBuyResourceWithRawResponse:
        return AsyncOpenToBuyResourceWithRawResponse(self._financial_accounts.open_to_buy)

    @cached_property
    def financial_transactions(self) -> AsyncFinancialTransactionsWithRawResponse:
        return AsyncFinancialTransactionsWithRawResponse(self._financial_accounts.financial_transactions)

    @cached_property
    def credit_configuration(self) -> AsyncCreditConfigurationWithRawResponse:
        return AsyncCreditConfigurationWithRawResponse(self._financial_accounts.credit_configuration)

    @cached_property
    def statements(self) -> AsyncStatementsWithRawResponse:
        return AsyncStatementsWithRawResponse(self._financial_accounts.statements)

    @cached_property
    def loan_tapes(self) -> AsyncLoanTapesWithRawResponse:
        return AsyncLoanTapesWithRawResponse(self._financial_accounts.loan_tapes)

    @cached_property
    def installment_plans(self) -> AsyncInstallmentPlansWithRawResponse:
        return AsyncInstallmentPlansWithRawResponse(self._financial_accounts.installment_plans)

    @cached_property
    def loan_tape_configuration(self) -> AsyncLoanTapeConfigurationResourceWithRawResponse:
        return AsyncLoanTapeConfigurationResourceWithRawResponse(self._financial_accounts.loan_tape_configuration)

    @cached_property
    def interest_tier_schedule(self) -> AsyncInterestTierScheduleResourceWithRawResponse:
        return AsyncInterestTierScheduleResourceWithRawResponse(self._financial_accounts.interest_tier_schedule)


class FinancialAccountsWithStreamingResponse:
    def __init__(self, financial_accounts: FinancialAccounts) -> None:
        self._financial_accounts = financial_accounts

        self.create = to_streamed_response_wrapper(
            financial_accounts.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            financial_accounts.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            financial_accounts.update,
        )
        self.list = to_streamed_response_wrapper(
            financial_accounts.list,
        )
        self.register_account_number = to_streamed_response_wrapper(
            financial_accounts.register_account_number,
        )
        self.update_status = to_streamed_response_wrapper(
            financial_accounts.update_status,
        )

    @cached_property
    def balances(self) -> BalancesWithStreamingResponse:
        return BalancesWithStreamingResponse(self._financial_accounts.balances)

    @cached_property
    def open_to_buy(self) -> OpenToBuyResourceWithStreamingResponse:
        return OpenToBuyResourceWithStreamingResponse(self._financial_accounts.open_to_buy)

    @cached_property
    def financial_transactions(self) -> FinancialTransactionsWithStreamingResponse:
        return FinancialTransactionsWithStreamingResponse(self._financial_accounts.financial_transactions)

    @cached_property
    def credit_configuration(self) -> CreditConfigurationWithStreamingResponse:
        return CreditConfigurationWithStreamingResponse(self._financial_accounts.credit_configuration)

    @cached_property
    def statements(self) -> StatementsWithStreamingResponse:
        return StatementsWithStreamingResponse(self._financial_accounts.statements)

    @cached_property
    def loan_tapes(self) -> LoanTapesWithStreamingResponse:
        return LoanTapesWithStreamingResponse(self._financial_accounts.loan_tapes)

    @cached_property
    def installment_plans(self) -> InstallmentPlansWithStreamingResponse:
        return InstallmentPlansWithStreamingResponse(self._financial_accounts.installment_plans)

    @cached_property
    def loan_tape_configuration(self) -> LoanTapeConfigurationResourceWithStreamingResponse:
        return LoanTapeConfigurationResourceWithStreamingResponse(self._financial_accounts.loan_tape_configuration)

    @cached_property
    def interest_tier_schedule(self) -> InterestTierScheduleResourceWithStreamingResponse:
        return InterestTierScheduleResourceWithStreamingResponse(self._financial_accounts.interest_tier_schedule)


class AsyncFinancialAccountsWithStreamingResponse:
    def __init__(self, financial_accounts: AsyncFinancialAccounts) -> None:
        self._financial_accounts = financial_accounts

        self.create = async_to_streamed_response_wrapper(
            financial_accounts.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            financial_accounts.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            financial_accounts.update,
        )
        self.list = async_to_streamed_response_wrapper(
            financial_accounts.list,
        )
        self.register_account_number = async_to_streamed_response_wrapper(
            financial_accounts.register_account_number,
        )
        self.update_status = async_to_streamed_response_wrapper(
            financial_accounts.update_status,
        )

    @cached_property
    def balances(self) -> AsyncBalancesWithStreamingResponse:
        return AsyncBalancesWithStreamingResponse(self._financial_accounts.balances)

    @cached_property
    def open_to_buy(self) -> AsyncOpenToBuyResourceWithStreamingResponse:
        return AsyncOpenToBuyResourceWithStreamingResponse(self._financial_accounts.open_to_buy)

    @cached_property
    def financial_transactions(self) -> AsyncFinancialTransactionsWithStreamingResponse:
        return AsyncFinancialTransactionsWithStreamingResponse(self._financial_accounts.financial_transactions)

    @cached_property
    def credit_configuration(self) -> AsyncCreditConfigurationWithStreamingResponse:
        return AsyncCreditConfigurationWithStreamingResponse(self._financial_accounts.credit_configuration)

    @cached_property
    def statements(self) -> AsyncStatementsWithStreamingResponse:
        return AsyncStatementsWithStreamingResponse(self._financial_accounts.statements)

    @cached_property
    def loan_tapes(self) -> AsyncLoanTapesWithStreamingResponse:
        return AsyncLoanTapesWithStreamingResponse(self._financial_accounts.loan_tapes)

    @cached_property
    def installment_plans(self) -> AsyncInstallmentPlansWithStreamingResponse:
        return AsyncInstallmentPlansWithStreamingResponse(self._financial_accounts.installment_plans)

    @cached_property
    def loan_tape_configuration(self) -> AsyncLoanTapeConfigurationResourceWithStreamingResponse:
        return AsyncLoanTapeConfigurationResourceWithStreamingResponse(self._financial_accounts.loan_tape_configuration)

    @cached_property
    def interest_tier_schedule(self) -> AsyncInterestTierScheduleResourceWithStreamingResponse:
        return AsyncInterestTierScheduleResourceWithStreamingResponse(self._financial_accounts.interest_tier_schedule)
