# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from .. import _legacy_response
from ..types import account_list_params, account_update_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import to_streamed_response_wrapper, async_to_streamed_response_wrapper
from ..pagination import SyncCursorPage, AsyncCursorPage
from .._base_client import AsyncPaginator, make_request_options
from ..types.account import Account
from ..types.signals_response import SignalsResponse
from ..types.account_spend_limits import AccountSpendLimits

__all__ = ["Accounts", "AsyncAccounts"]


class Accounts(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AccountsWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/lithic-com/lithic-python#accessing-raw-response-data-eg-headers
        """
        return AccountsWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AccountsWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/lithic-com/lithic-python#with_streaming_response
        """
        return AccountsWithStreamingResponse(self)

    def retrieve(
        self,
        account_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Account:
        """
        Get account configuration such as spend limits.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_token:
            raise ValueError(f"Expected a non-empty value for `account_token` but received {account_token!r}")
        return self._get(
            path_template("/v1/accounts/{account_token}", account_token=account_token),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Account,
        )

    def update(
        self,
        account_token: str,
        *,
        comment: str | Omit = omit,
        daily_spend_limit: int | Omit = omit,
        lifetime_spend_limit: int | Omit = omit,
        monthly_spend_limit: int | Omit = omit,
        state: Literal["ACTIVE", "PAUSED", "CLOSED"] | Omit = omit,
        substatus: Optional[
            Literal[
                "FRAUD_IDENTIFIED",
                "SUSPICIOUS_ACTIVITY",
                "RISK_VIOLATION",
                "END_USER_REQUEST",
                "ISSUER_REQUEST",
                "NOT_ACTIVE",
                "INTERNAL_REVIEW",
                "OTHER",
            ]
        ]
        | Omit = omit,
        verification_address: account_update_params.VerificationAddress | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Account:
        """Update account configuration such as state or spend limits.

        Can only be run on
        accounts that are part of the program managed by this API key. Accounts that are
        in the `PAUSED` state will not be able to transact or create new cards.

        Args:
          comment: Additional context or information related to the account.

          daily_spend_limit: Amount (in cents) for the account's daily spend limit (e.g. 100000 would be a
              $1,000 limit). A spend limit of 0 means that no daily spend limit is enforced.
              Clients onboarded on or after February 1, 2026 have no default account spend
              limits. For clients onboarded before that date that do not use Auth Stream
              Access, new accounts have a default daily spend limit of $1,250

          lifetime_spend_limit: Amount (in cents) for the account's lifetime spend limit (e.g. 100000 would be a
              $1,000 limit). Once this limit is reached, no transactions will be accepted on
              any card created for this account until the limit is updated. A spend limit of 0
              means that no lifetime spend limit is enforced

          monthly_spend_limit: Amount (in cents) for the account's monthly spend limit (e.g. 100000 would be a
              $1,000 limit). A spend limit of 0 means that no monthly spend limit is enforced.
              Clients onboarded on or after February 1, 2026 have no default account spend
              limits. For clients onboarded before that date that do not use Auth Stream
              Access, new accounts have a default monthly spend limit of $5,000

          state: Account states.

          substatus:
              Account state substatus values:

              - `FRAUD_IDENTIFIED` - The account has been recognized as being created or used
                with stolen or fabricated identity information, encompassing both true
                identity theft and synthetic identities.
              - `SUSPICIOUS_ACTIVITY` - The account has exhibited suspicious behavior, such as
                unauthorized access or fraudulent transactions, necessitating further
                investigation.
              - `RISK_VIOLATION` - The account has been involved in deliberate misuse by the
                legitimate account holder. Examples include disputing valid transactions
                without cause, falsely claiming non-receipt of goods, or engaging in
                intentional bust-out schemes to exploit account services.
              - `END_USER_REQUEST` - The account holder has voluntarily requested the closure
                of the account for personal reasons. This encompasses situations such as
                bankruptcy, other financial considerations, or the account holder's death.
              - `ISSUER_REQUEST` - The issuer has initiated the closure of the account due to
                business strategy, risk management, inactivity, product changes, regulatory
                concerns, or violations of terms and conditions.
              - `NOT_ACTIVE` - The account has not had any transactions or payment activity
                within a specified period. This status applies to accounts that are paused or
                closed due to inactivity.
              - `INTERNAL_REVIEW` - The account is temporarily paused pending further internal
                review. In future implementations, this status may prevent clients from
                activating the account via APIs until the review is completed.
              - `OTHER` - The reason for the account's current status does not fall into any
                of the above categories. A comment should be provided to specify the
                particular reason.

          verification_address: Address used during Address Verification Service (AVS) checks during
              transactions if enabled via Auth Rules. This field is deprecated as AVS checks
              are no longer supported by Auth Rules. The field will be removed from the schema
              in a future release.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not account_token:
            raise ValueError(f"Expected a non-empty value for `account_token` but received {account_token!r}")
        return self._patch(
            path_template("/v1/accounts/{account_token}", account_token=account_token),
            body=maybe_transform(
                {
                    "comment": comment,
                    "daily_spend_limit": daily_spend_limit,
                    "lifetime_spend_limit": lifetime_spend_limit,
                    "monthly_spend_limit": monthly_spend_limit,
                    "state": state,
                    "substatus": substatus,
                    "verification_address": verification_address,
                },
                account_update_params.AccountUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Account,
        )

    def list(
        self,
        *,
        begin: Union[str, datetime] | Omit = omit,
        end: Union[str, datetime] | Omit = omit,
        ending_before: str | Omit = omit,
        page_size: int | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[Account]:
        """List account configurations.

        Args:
          begin: Date string in RFC 3339 format.

        Only entries created on or after the specified
              time will be included. UTC time zone.

          end: Date string in RFC 3339 format. Only entries created before the specified time
              will be included. UTC time zone.

          ending_before: A cursor representing an item's token before which a page of results should end.
              Used to retrieve the previous page of results before this item.

          page_size: Page size (for pagination).

          starting_after: A cursor representing an item's token after which a page of results should
              begin. Used to retrieve the next page of results after this item.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/accounts",
            page=SyncCursorPage[Account],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "begin": begin,
                        "end": end,
                        "ending_before": ending_before,
                        "page_size": page_size,
                        "starting_after": starting_after,
                    },
                    account_list_params.AccountListParams,
                ),
            ),
            model=Account,
        )

    def retrieve_signals(
        self,
        account_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SignalsResponse:
        """
        Returns behavioral feature state derived from an account's transaction history.

        These signals expose the same data used by behavioral rule attributes (e.g.
        `AMOUNT_Z_SCORE` with `scope: ACCOUNT`, `IS_NEW_COUNTRY` with `scope: ACCOUNT`)
        and custom code `TRANSACTION_HISTORY_SIGNALS` features, allowing clients to
        inspect feature values before writing rules and debug rule behavior.

        Note: 3DS fields are not available at the account scope and will be null.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_token:
            raise ValueError(f"Expected a non-empty value for `account_token` but received {account_token!r}")
        return self._get(
            path_template("/v1/accounts/{account_token}/signals", account_token=account_token),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SignalsResponse,
        )

    def retrieve_spend_limits(
        self,
        account_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountSpendLimits:
        """
        Get an Account's available spend limits, which is based on the spend limit
        configured on the Account and the amount already spent over the spend limit's
        duration. For example, if the Account has a daily spend limit of $1000
        configured, and has spent $600 in the last 24 hours, the available spend limit
        returned would be $400.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_token:
            raise ValueError(f"Expected a non-empty value for `account_token` but received {account_token!r}")
        return self._get(
            path_template("/v1/accounts/{account_token}/spend_limits", account_token=account_token),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AccountSpendLimits,
        )


class AsyncAccounts(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAccountsWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/lithic-com/lithic-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAccountsWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAccountsWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/lithic-com/lithic-python#with_streaming_response
        """
        return AsyncAccountsWithStreamingResponse(self)

    async def retrieve(
        self,
        account_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Account:
        """
        Get account configuration such as spend limits.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_token:
            raise ValueError(f"Expected a non-empty value for `account_token` but received {account_token!r}")
        return await self._get(
            path_template("/v1/accounts/{account_token}", account_token=account_token),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Account,
        )

    async def update(
        self,
        account_token: str,
        *,
        comment: str | Omit = omit,
        daily_spend_limit: int | Omit = omit,
        lifetime_spend_limit: int | Omit = omit,
        monthly_spend_limit: int | Omit = omit,
        state: Literal["ACTIVE", "PAUSED", "CLOSED"] | Omit = omit,
        substatus: Optional[
            Literal[
                "FRAUD_IDENTIFIED",
                "SUSPICIOUS_ACTIVITY",
                "RISK_VIOLATION",
                "END_USER_REQUEST",
                "ISSUER_REQUEST",
                "NOT_ACTIVE",
                "INTERNAL_REVIEW",
                "OTHER",
            ]
        ]
        | Omit = omit,
        verification_address: account_update_params.VerificationAddress | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Account:
        """Update account configuration such as state or spend limits.

        Can only be run on
        accounts that are part of the program managed by this API key. Accounts that are
        in the `PAUSED` state will not be able to transact or create new cards.

        Args:
          comment: Additional context or information related to the account.

          daily_spend_limit: Amount (in cents) for the account's daily spend limit (e.g. 100000 would be a
              $1,000 limit). A spend limit of 0 means that no daily spend limit is enforced.
              Clients onboarded on or after February 1, 2026 have no default account spend
              limits. For clients onboarded before that date that do not use Auth Stream
              Access, new accounts have a default daily spend limit of $1,250

          lifetime_spend_limit: Amount (in cents) for the account's lifetime spend limit (e.g. 100000 would be a
              $1,000 limit). Once this limit is reached, no transactions will be accepted on
              any card created for this account until the limit is updated. A spend limit of 0
              means that no lifetime spend limit is enforced

          monthly_spend_limit: Amount (in cents) for the account's monthly spend limit (e.g. 100000 would be a
              $1,000 limit). A spend limit of 0 means that no monthly spend limit is enforced.
              Clients onboarded on or after February 1, 2026 have no default account spend
              limits. For clients onboarded before that date that do not use Auth Stream
              Access, new accounts have a default monthly spend limit of $5,000

          state: Account states.

          substatus:
              Account state substatus values:

              - `FRAUD_IDENTIFIED` - The account has been recognized as being created or used
                with stolen or fabricated identity information, encompassing both true
                identity theft and synthetic identities.
              - `SUSPICIOUS_ACTIVITY` - The account has exhibited suspicious behavior, such as
                unauthorized access or fraudulent transactions, necessitating further
                investigation.
              - `RISK_VIOLATION` - The account has been involved in deliberate misuse by the
                legitimate account holder. Examples include disputing valid transactions
                without cause, falsely claiming non-receipt of goods, or engaging in
                intentional bust-out schemes to exploit account services.
              - `END_USER_REQUEST` - The account holder has voluntarily requested the closure
                of the account for personal reasons. This encompasses situations such as
                bankruptcy, other financial considerations, or the account holder's death.
              - `ISSUER_REQUEST` - The issuer has initiated the closure of the account due to
                business strategy, risk management, inactivity, product changes, regulatory
                concerns, or violations of terms and conditions.
              - `NOT_ACTIVE` - The account has not had any transactions or payment activity
                within a specified period. This status applies to accounts that are paused or
                closed due to inactivity.
              - `INTERNAL_REVIEW` - The account is temporarily paused pending further internal
                review. In future implementations, this status may prevent clients from
                activating the account via APIs until the review is completed.
              - `OTHER` - The reason for the account's current status does not fall into any
                of the above categories. A comment should be provided to specify the
                particular reason.

          verification_address: Address used during Address Verification Service (AVS) checks during
              transactions if enabled via Auth Rules. This field is deprecated as AVS checks
              are no longer supported by Auth Rules. The field will be removed from the schema
              in a future release.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not account_token:
            raise ValueError(f"Expected a non-empty value for `account_token` but received {account_token!r}")
        return await self._patch(
            path_template("/v1/accounts/{account_token}", account_token=account_token),
            body=await async_maybe_transform(
                {
                    "comment": comment,
                    "daily_spend_limit": daily_spend_limit,
                    "lifetime_spend_limit": lifetime_spend_limit,
                    "monthly_spend_limit": monthly_spend_limit,
                    "state": state,
                    "substatus": substatus,
                    "verification_address": verification_address,
                },
                account_update_params.AccountUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Account,
        )

    def list(
        self,
        *,
        begin: Union[str, datetime] | Omit = omit,
        end: Union[str, datetime] | Omit = omit,
        ending_before: str | Omit = omit,
        page_size: int | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Account, AsyncCursorPage[Account]]:
        """List account configurations.

        Args:
          begin: Date string in RFC 3339 format.

        Only entries created on or after the specified
              time will be included. UTC time zone.

          end: Date string in RFC 3339 format. Only entries created before the specified time
              will be included. UTC time zone.

          ending_before: A cursor representing an item's token before which a page of results should end.
              Used to retrieve the previous page of results before this item.

          page_size: Page size (for pagination).

          starting_after: A cursor representing an item's token after which a page of results should
              begin. Used to retrieve the next page of results after this item.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/accounts",
            page=AsyncCursorPage[Account],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "begin": begin,
                        "end": end,
                        "ending_before": ending_before,
                        "page_size": page_size,
                        "starting_after": starting_after,
                    },
                    account_list_params.AccountListParams,
                ),
            ),
            model=Account,
        )

    async def retrieve_signals(
        self,
        account_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SignalsResponse:
        """
        Returns behavioral feature state derived from an account's transaction history.

        These signals expose the same data used by behavioral rule attributes (e.g.
        `AMOUNT_Z_SCORE` with `scope: ACCOUNT`, `IS_NEW_COUNTRY` with `scope: ACCOUNT`)
        and custom code `TRANSACTION_HISTORY_SIGNALS` features, allowing clients to
        inspect feature values before writing rules and debug rule behavior.

        Note: 3DS fields are not available at the account scope and will be null.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_token:
            raise ValueError(f"Expected a non-empty value for `account_token` but received {account_token!r}")
        return await self._get(
            path_template("/v1/accounts/{account_token}/signals", account_token=account_token),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SignalsResponse,
        )

    async def retrieve_spend_limits(
        self,
        account_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountSpendLimits:
        """
        Get an Account's available spend limits, which is based on the spend limit
        configured on the Account and the amount already spent over the spend limit's
        duration. For example, if the Account has a daily spend limit of $1000
        configured, and has spent $600 in the last 24 hours, the available spend limit
        returned would be $400.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_token:
            raise ValueError(f"Expected a non-empty value for `account_token` but received {account_token!r}")
        return await self._get(
            path_template("/v1/accounts/{account_token}/spend_limits", account_token=account_token),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AccountSpendLimits,
        )


class AccountsWithRawResponse:
    def __init__(self, accounts: Accounts) -> None:
        self._accounts = accounts

        self.retrieve = _legacy_response.to_raw_response_wrapper(
            accounts.retrieve,
        )
        self.update = _legacy_response.to_raw_response_wrapper(
            accounts.update,
        )
        self.list = _legacy_response.to_raw_response_wrapper(
            accounts.list,
        )
        self.retrieve_signals = _legacy_response.to_raw_response_wrapper(
            accounts.retrieve_signals,
        )
        self.retrieve_spend_limits = _legacy_response.to_raw_response_wrapper(
            accounts.retrieve_spend_limits,
        )


class AsyncAccountsWithRawResponse:
    def __init__(self, accounts: AsyncAccounts) -> None:
        self._accounts = accounts

        self.retrieve = _legacy_response.async_to_raw_response_wrapper(
            accounts.retrieve,
        )
        self.update = _legacy_response.async_to_raw_response_wrapper(
            accounts.update,
        )
        self.list = _legacy_response.async_to_raw_response_wrapper(
            accounts.list,
        )
        self.retrieve_signals = _legacy_response.async_to_raw_response_wrapper(
            accounts.retrieve_signals,
        )
        self.retrieve_spend_limits = _legacy_response.async_to_raw_response_wrapper(
            accounts.retrieve_spend_limits,
        )


class AccountsWithStreamingResponse:
    def __init__(self, accounts: Accounts) -> None:
        self._accounts = accounts

        self.retrieve = to_streamed_response_wrapper(
            accounts.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            accounts.update,
        )
        self.list = to_streamed_response_wrapper(
            accounts.list,
        )
        self.retrieve_signals = to_streamed_response_wrapper(
            accounts.retrieve_signals,
        )
        self.retrieve_spend_limits = to_streamed_response_wrapper(
            accounts.retrieve_spend_limits,
        )


class AsyncAccountsWithStreamingResponse:
    def __init__(self, accounts: AsyncAccounts) -> None:
        self._accounts = accounts

        self.retrieve = async_to_streamed_response_wrapper(
            accounts.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            accounts.update,
        )
        self.list = async_to_streamed_response_wrapper(
            accounts.list,
        )
        self.retrieve_signals = async_to_streamed_response_wrapper(
            accounts.retrieve_signals,
        )
        self.retrieve_spend_limits = async_to_streamed_response_wrapper(
            accounts.retrieve_spend_limits,
        )
