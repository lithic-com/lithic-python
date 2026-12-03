# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, Dict, List, Union, Optional, cast
from datetime import date, datetime
from typing_extensions import Literal, overload

import httpx

from .... import _legacy_response
from ...._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import path_template, required_args, maybe_transform, async_maybe_transform
from .backtests import (
    Backtests,
    AsyncBacktests,
    BacktestsWithRawResponse,
    AsyncBacktestsWithRawResponse,
    BacktestsWithStreamingResponse,
    AsyncBacktestsWithStreamingResponse,
)
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import to_streamed_response_wrapper, async_to_streamed_response_wrapper
from ....pagination import SyncCursorPage, AsyncCursorPage
from ...._base_client import AsyncPaginator, make_request_options
from ....types.auth_rules import (
    EventStream,
    v2_list_params,
    v2_draft_params,
    v2_create_params,
    v2_update_params,
    v2_list_results_params,
    v2_retrieve_report_params,
    v2_update_entities_params,
    v2_retrieve_features_params,
)
from ....types.auth_rules.auth_rule import AuthRule
from ....types.auth_rules.event_stream import EventStream
from ....types.auth_rules.auth_rule_entities_param import AuthRuleEntitiesParam
from ....types.auth_rules.v2_list_results_response import V2ListResultsResponse
from ....types.auth_rules.v2_list_versions_response import V2ListVersionsResponse
from ....types.auth_rules.v2_retrieve_report_response import V2RetrieveReportResponse
from ....types.auth_rules.v2_retrieve_features_response import V2RetrieveFeaturesResponse

__all__ = ["V2", "AsyncV2"]


class V2(SyncAPIResource):
    @cached_property
    def backtests(self) -> Backtests:
        return Backtests(self._client)

    @cached_property
    def with_raw_response(self) -> V2WithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/lithic-com/lithic-python#accessing-raw-response-data-eg-headers
        """
        return V2WithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> V2WithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/lithic-com/lithic-python#with_streaming_response
        """
        return V2WithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        entities: AuthRuleEntitiesParam,
        parameters: v2_create_params.RuleParameters,
        type: Literal["VELOCITY_LIMIT", "MERCHANT_LOCK", "CONDITIONAL_ACTION", "TYPESCRIPT_CODE", "OTHER"],
        event_stream: EventStream | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Creates a new V2 Auth rule in draft mode

        Args:
          entities: The entities an Auth Rule applies to (`include`) and does not apply to
              (`exclude`). An exclusion overrides an inclusion, so a card excluded here is
              skipped even when the program, its account or one of its tags is included.

              The rule's resulting entities must satisfy these constraints after any write:

              - `include` must contain at least one entity.
              - If `PROGRAM` is included, it must be the only included entity.
              - `PROGRAM` cannot be excluded.
              - An entity cannot appear in both `include` and `exclude`, or twice in the same
                list.
              - A rule can have at most 1,000 entities across `include` and `exclude`, not
                counting `PROGRAM`.
              - Entity types must be valid for the rule's event stream.
              - `CARD`, `ACCOUNT` and `BUSINESS_ACCOUNT` tokens must belong to your program.

          parameters: Parameters for the Auth Rule

          type: The type of Auth Rule. For certain rule types, this determines the event stream
              during which it will be evaluated. For rules that can be applied to one of
              several event streams, the effective one is defined by the separate
              `event_stream` field.

              - `VELOCITY_LIMIT`: AUTHORIZATION or ASA_FALLBACK_AUTHORIZATION event stream.
              - `MERCHANT_LOCK`: AUTHORIZATION event stream.
              - `CONDITIONAL_ACTION`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `TYPESCRIPT_CODE`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `OTHER`: A rule whose type is not exposed through this API. Rules of this type
                are read-only; `OTHER` cannot be used when creating a rule.

          event_stream: The event stream during which the rule will be evaluated.

          name: Auth Rule Name

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def create(
        self,
        *,
        parameters: v2_create_params.AccountLevelRuleParameters,
        type: Literal["VELOCITY_LIMIT", "MERCHANT_LOCK", "CONDITIONAL_ACTION", "TYPESCRIPT_CODE", "OTHER"],
        account_tokens: SequenceNotStr[str] | Omit = omit,
        business_account_tokens: SequenceNotStr[str] | Omit = omit,
        event_stream: EventStream | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Creates a new V2 Auth rule in draft mode

        Args:
          parameters: Parameters for the Auth Rule

          type: The type of Auth Rule. For certain rule types, this determines the event stream
              during which it will be evaluated. For rules that can be applied to one of
              several event streams, the effective one is defined by the separate
              `event_stream` field.

              - `VELOCITY_LIMIT`: AUTHORIZATION or ASA_FALLBACK_AUTHORIZATION event stream.
              - `MERCHANT_LOCK`: AUTHORIZATION event stream.
              - `CONDITIONAL_ACTION`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `TYPESCRIPT_CODE`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `OTHER`: A rule whose type is not exposed through this API. Rules of this type
                are read-only; `OTHER` cannot be used when creating a rule.

          account_tokens: Deprecated: Use `entities.include` with `ACCOUNT` entities instead.

              Account tokens to which the Auth Rule applies.

          business_account_tokens: Deprecated: Use `entities.include` with `BUSINESS_ACCOUNT` entities instead.

              Business Account tokens to which the Auth Rule applies.

          event_stream: The event stream during which the rule will be evaluated.

          name: Auth Rule Name

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def create(
        self,
        *,
        card_tokens: SequenceNotStr[str],
        parameters: v2_create_params.CardLevelRuleParameters,
        type: Literal["VELOCITY_LIMIT", "MERCHANT_LOCK", "CONDITIONAL_ACTION", "TYPESCRIPT_CODE", "OTHER"],
        event_stream: EventStream | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Creates a new V2 Auth rule in draft mode

        Args:
          card_tokens: Deprecated: Use `entities.include` with `CARD` entities instead.

              Card tokens to which the Auth Rule applies. Cards the rule applies to through a
              `CARD_TAG` entity are not listed.

          parameters: Parameters for the Auth Rule

          type: The type of Auth Rule. For certain rule types, this determines the event stream
              during which it will be evaluated. For rules that can be applied to one of
              several event streams, the effective one is defined by the separate
              `event_stream` field.

              - `VELOCITY_LIMIT`: AUTHORIZATION or ASA_FALLBACK_AUTHORIZATION event stream.
              - `MERCHANT_LOCK`: AUTHORIZATION event stream.
              - `CONDITIONAL_ACTION`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `TYPESCRIPT_CODE`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `OTHER`: A rule whose type is not exposed through this API. Rules of this type
                are read-only; `OTHER` cannot be used when creating a rule.

          event_stream: The event stream during which the rule will be evaluated.

          name: Auth Rule Name

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def create(
        self,
        *,
        parameters: v2_create_params.ProgramLevelRuleParameters,
        program_level: bool,
        type: Literal["VELOCITY_LIMIT", "MERCHANT_LOCK", "CONDITIONAL_ACTION", "TYPESCRIPT_CODE", "OTHER"],
        event_stream: EventStream | Omit = omit,
        excluded_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_business_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_card_tokens: SequenceNotStr[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Creates a new V2 Auth rule in draft mode

        Args:
          parameters: Parameters for the Auth Rule

          program_level: Deprecated: Use `entities.include` with a `PROGRAM` entity instead.

              Whether the Auth Rule applies to all authorizations on the card program.

          type: The type of Auth Rule. For certain rule types, this determines the event stream
              during which it will be evaluated. For rules that can be applied to one of
              several event streams, the effective one is defined by the separate
              `event_stream` field.

              - `VELOCITY_LIMIT`: AUTHORIZATION or ASA_FALLBACK_AUTHORIZATION event stream.
              - `MERCHANT_LOCK`: AUTHORIZATION event stream.
              - `CONDITIONAL_ACTION`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `TYPESCRIPT_CODE`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `OTHER`: A rule whose type is not exposed through this API. Rules of this type
                are read-only; `OTHER` cannot be used when creating a rule.

          event_stream: The event stream during which the rule will be evaluated.

          excluded_account_tokens: Deprecated: Use `entities.exclude` with `ACCOUNT` entities instead.

              Account tokens to which the Auth Rule does not apply.

          excluded_business_account_tokens: Deprecated: Use `entities.exclude` with `BUSINESS_ACCOUNT` entities instead.

              Business account tokens to which the Auth Rule does not apply.

          excluded_card_tokens: Deprecated: Use `entities.exclude` with `CARD` entities instead.

              Card tokens to which the Auth Rule does not apply. Cards excluded through a
              `CARD_TAG` entity are not listed.

          name: Auth Rule Name

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @required_args(
        ["entities", "parameters", "type"],
        ["parameters", "type"],
        ["card_tokens", "parameters", "type"],
        ["parameters", "program_level", "type"],
    )
    def create(
        self,
        *,
        entities: AuthRuleEntitiesParam | Omit = omit,
        parameters: v2_create_params.RuleParameters
        | v2_create_params.AccountLevelRuleParameters
        | v2_create_params.CardLevelRuleParameters
        | v2_create_params.ProgramLevelRuleParameters,
        type: Literal["VELOCITY_LIMIT", "MERCHANT_LOCK", "CONDITIONAL_ACTION", "TYPESCRIPT_CODE", "OTHER"],
        event_stream: EventStream | Omit = omit,
        name: Optional[str] | Omit = omit,
        account_tokens: SequenceNotStr[str] | Omit = omit,
        business_account_tokens: SequenceNotStr[str] | Omit = omit,
        card_tokens: SequenceNotStr[str] | Omit = omit,
        program_level: bool | Omit = omit,
        excluded_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_business_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_card_tokens: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        return self._post(
            "/v2/auth_rules",
            body=maybe_transform(
                {
                    "entities": entities,
                    "parameters": parameters,
                    "type": type,
                    "event_stream": event_stream,
                    "name": name,
                    "account_tokens": account_tokens,
                    "business_account_tokens": business_account_tokens,
                    "card_tokens": card_tokens,
                    "program_level": program_level,
                    "excluded_account_tokens": excluded_account_tokens,
                    "excluded_business_account_tokens": excluded_business_account_tokens,
                    "excluded_card_tokens": excluded_card_tokens,
                },
                v2_create_params.V2CreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AuthRule,
        )

    def retrieve(
        self,
        auth_rule_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AuthRule:
        """
        Fetches a V2 Auth rule by its token

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return self._get(
            path_template("/v2/auth_rules/{auth_rule_token}", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AuthRule,
        )

    @overload
    def update(
        self,
        auth_rule_token: str,
        *,
        entities: AuthRuleEntitiesParam | Omit = omit,
        name: Optional[str] | Omit = omit,
        state: Literal["INACTIVE"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Updates a V2 Auth rule's properties

        If `entities` is provided, this will replace the rule's existing entities with
        the provided `include` and `exclude` lists. To change entities incrementally,
        use `PATCH /v2/auth_rules/{auth_rule_token}/entities` instead.

        Args:
          entities: The entities an Auth Rule applies to (`include`) and does not apply to
              (`exclude`). An exclusion overrides an inclusion, so a card excluded here is
              skipped even when the program, its account or one of its tags is included.

              The rule's resulting entities must satisfy these constraints after any write:

              - `include` must contain at least one entity.
              - If `PROGRAM` is included, it must be the only included entity.
              - `PROGRAM` cannot be excluded.
              - An entity cannot appear in both `include` and `exclude`, or twice in the same
                list.
              - A rule can have at most 1,000 entities across `include` and `exclude`, not
                counting `PROGRAM`.
              - Entity types must be valid for the rule's event stream.
              - `CARD`, `ACCOUNT` and `BUSINESS_ACCOUNT` tokens must belong to your program.

          name: Auth Rule Name

          state: The desired state of the Auth Rule.

              Note that only deactivating an Auth Rule through this endpoint is supported at
              this time. If you need to (re-)activate an Auth Rule the /promote endpoint
              should be used to promote a draft to the currently active version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def update(
        self,
        auth_rule_token: str,
        *,
        account_tokens: SequenceNotStr[str] | Omit = omit,
        business_account_tokens: SequenceNotStr[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        state: Literal["INACTIVE"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Updates a V2 Auth rule's properties

        If `entities` is provided, this will replace the rule's existing entities with
        the provided `include` and `exclude` lists. To change entities incrementally,
        use `PATCH /v2/auth_rules/{auth_rule_token}/entities` instead.

        Args:
          account_tokens: Deprecated: Use `entities.include` with `ACCOUNT` entities instead.

              Account tokens to which the Auth Rule applies.

          business_account_tokens: Deprecated: Use `entities.include` with `BUSINESS_ACCOUNT` entities instead.

              Business Account tokens to which the Auth Rule applies.

          name: Auth Rule Name

          state: The desired state of the Auth Rule.

              Note that only deactivating an Auth Rule through this endpoint is supported at
              this time. If you need to (re-)activate an Auth Rule the /promote endpoint
              should be used to promote a draft to the currently active version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def update(
        self,
        auth_rule_token: str,
        *,
        card_tokens: SequenceNotStr[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        state: Literal["INACTIVE"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Updates a V2 Auth rule's properties

        If `entities` is provided, this will replace the rule's existing entities with
        the provided `include` and `exclude` lists. To change entities incrementally,
        use `PATCH /v2/auth_rules/{auth_rule_token}/entities` instead.

        Args:
          card_tokens: Deprecated: Use `entities.include` with `CARD` entities instead.

              Card tokens to which the Auth Rule applies. Cards the rule applies to through a
              `CARD_TAG` entity are not listed.

          name: Auth Rule Name

          state: The desired state of the Auth Rule.

              Note that only deactivating an Auth Rule through this endpoint is supported at
              this time. If you need to (re-)activate an Auth Rule the /promote endpoint
              should be used to promote a draft to the currently active version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def update(
        self,
        auth_rule_token: str,
        *,
        excluded_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_business_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_card_tokens: SequenceNotStr[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        program_level: bool | Omit = omit,
        state: Literal["INACTIVE"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Updates a V2 Auth rule's properties

        If `entities` is provided, this will replace the rule's existing entities with
        the provided `include` and `exclude` lists. To change entities incrementally,
        use `PATCH /v2/auth_rules/{auth_rule_token}/entities` instead.

        Args:
          excluded_account_tokens: Deprecated: Use `entities.exclude` with `ACCOUNT` entities instead.

              Account tokens to which the Auth Rule does not apply.

          excluded_business_account_tokens: Deprecated: Use `entities.exclude` with `BUSINESS_ACCOUNT` entities instead.

              Business account tokens to which the Auth Rule does not apply.

          excluded_card_tokens: Deprecated: Use `entities.exclude` with `CARD` entities instead.

              Card tokens to which the Auth Rule does not apply. Cards excluded through a
              `CARD_TAG` entity are not listed.

          name: Auth Rule Name

          program_level: Deprecated: Use `entities.include` with a `PROGRAM` entity instead.

              Whether the Auth Rule applies to all authorizations on the card program.

          state: The desired state of the Auth Rule.

              Note that only deactivating an Auth Rule through this endpoint is supported at
              this time. If you need to (re-)activate an Auth Rule the /promote endpoint
              should be used to promote a draft to the currently active version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    def update(
        self,
        auth_rule_token: str,
        *,
        entities: AuthRuleEntitiesParam | Omit = omit,
        name: Optional[str] | Omit = omit,
        state: Literal["INACTIVE"] | Omit = omit,
        account_tokens: SequenceNotStr[str] | Omit = omit,
        business_account_tokens: SequenceNotStr[str] | Omit = omit,
        card_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_business_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_card_tokens: SequenceNotStr[str] | Omit = omit,
        program_level: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return self._patch(
            path_template("/v2/auth_rules/{auth_rule_token}", auth_rule_token=auth_rule_token),
            body=maybe_transform(
                {
                    "entities": entities,
                    "name": name,
                    "state": state,
                    "account_tokens": account_tokens,
                    "business_account_tokens": business_account_tokens,
                    "card_tokens": card_tokens,
                    "excluded_account_tokens": excluded_account_tokens,
                    "excluded_business_account_tokens": excluded_business_account_tokens,
                    "excluded_card_tokens": excluded_card_tokens,
                    "program_level": program_level,
                },
                v2_update_params.V2UpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AuthRule,
        )

    def list(
        self,
        *,
        account_token: str | Omit = omit,
        business_account_token: str | Omit = omit,
        card_tags: Dict[str, str] | Omit = omit,
        card_token: str | Omit = omit,
        ending_before: str | Omit = omit,
        event_stream: EventStream | Omit = omit,
        event_streams: List[EventStream] | Omit = omit,
        page_size: int | Omit = omit,
        scope: Literal["PROGRAM", "ACCOUNT", "BUSINESS_ACCOUNT", "CARD", "ANY"] | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[AuthRule]:
        """
        Lists V2 Auth rules

        Args:
          account_token: Only return Auth Rules that are bound to the provided account token.

          business_account_token: Only return Auth Rules that are bound to the provided business account token.

          card_tags: Only return Auth Rules that would apply to a card carrying all of these tags,
              e.g. `card_tags[segment]=gold&card_tags[region]=eu`. Returns rules bound to any
              of the tags and leaves out rules that exclude one of them. Each key may be given
              once, with up to 10 keys. Cannot be combined with `card_token`, `account_token`
              or `business_account_token`.

          card_token: Only return Auth Rules that are bound to the provided card token.

          ending_before: A cursor representing an item's token before which a page of results should end.
              Used to retrieve the previous page of results before this item.

          event_stream: Deprecated: Use event_streams instead. Only return Auth rules that are executed
              during the provided event stream.

          event_streams: Only return Auth rules that are executed during any of the provided event
              streams. If event_streams and event_stream are specified, the values will be
              combined.

          page_size: Page size (for pagination).

          scope: Only return Auth Rules that are bound to the provided scope. When no token is
              provided, `CARD` also returns Auth Rules that include a `CARD_TAG` entity.

          starting_after: A cursor representing an item's token after which a page of results should
              begin. Used to retrieve the next page of results after this item.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v2/auth_rules",
            page=SyncCursorPage[AuthRule],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_token": account_token,
                        "business_account_token": business_account_token,
                        "card_tags": card_tags,
                        "card_token": card_token,
                        "ending_before": ending_before,
                        "event_stream": event_stream,
                        "event_streams": event_streams,
                        "page_size": page_size,
                        "scope": scope,
                        "starting_after": starting_after,
                    },
                    v2_list_params.V2ListParams,
                ),
            ),
            model=AuthRule,
        )

    def delete(
        self,
        auth_rule_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Deletes a V2 Auth rule

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return self._delete(
            path_template("/v2/auth_rules/{auth_rule_token}", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def draft(
        self,
        auth_rule_token: str,
        *,
        parameters: Optional[v2_draft_params.Parameters] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Creates a new draft version of a rule that will be ran in shadow mode.

        This can also be utilized to reset the draft parameters, causing a draft version
        to no longer be ran in shadow mode.

        Args:
          parameters: Parameters for the Auth Rule

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return self._post(
            path_template("/v2/auth_rules/{auth_rule_token}/draft", auth_rule_token=auth_rule_token),
            body=maybe_transform({"parameters": parameters}, v2_draft_params.V2DraftParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AuthRule,
        )

    def list_results(
        self,
        *,
        auth_rule_token: str | Omit = omit,
        begin: Union[str, datetime] | Omit = omit,
        end: Union[str, datetime] | Omit = omit,
        ending_before: str | Omit = omit,
        event_token: str | Omit = omit,
        has_actions: bool | Omit = omit,
        page_size: int | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[V2ListResultsResponse]:
        """
        Lists Auth Rule evaluation results.

        **Limitations:**

        - Results are available for the past 3 months only
        - At least one filter (`event_token` or `auth_rule_token`) must be provided
        - When filtering by `event_token`, pagination is not supported

        Args:
          auth_rule_token: Filter by Auth Rule token

          begin: Date string in RFC 3339 format. Only events evaluated on or after the specified
              time will be included. UTC time zone.

          end: Date string in RFC 3339 format. Only events evaluated before the specified time
              will be included. UTC time zone.

          ending_before: A cursor representing an item's token before which a page of results should end.
              Used to retrieve the previous page of results before this item.

          event_token: Filter by event token

          has_actions: Filter by whether the rule evaluation produced any actions. When not provided,
              all results are returned.

          page_size: Page size (for pagination).

          starting_after: A cursor representing an item's token after which a page of results should
              begin. Used to retrieve the next page of results after this item.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v2/auth_rules/results",
            page=SyncCursorPage[V2ListResultsResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "auth_rule_token": auth_rule_token,
                        "begin": begin,
                        "end": end,
                        "ending_before": ending_before,
                        "event_token": event_token,
                        "has_actions": has_actions,
                        "page_size": page_size,
                        "starting_after": starting_after,
                    },
                    v2_list_results_params.V2ListResultsParams,
                ),
            ),
            model=cast(Any, V2ListResultsResponse),  # Union types cannot be passed in as arguments in the type system
        )

    def list_versions(
        self,
        auth_rule_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> V2ListVersionsResponse:
        """
        Returns all versions of an auth rule, sorted by version number descending
        (newest first).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return self._get(
            path_template("/v2/auth_rules/{auth_rule_token}/versions", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=V2ListVersionsResponse,
        )

    def promote(
        self,
        auth_rule_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Promotes the draft version of an Auth rule to the currently active version such
        that it is enforced in the respective stream.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return self._post(
            path_template("/v2/auth_rules/{auth_rule_token}/promote", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AuthRule,
        )

    def retrieve_features(
        self,
        auth_rule_token: str,
        *,
        account_token: str | Omit = omit,
        card_token: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> V2RetrieveFeaturesResponse:
        """
        Fetches the current calculated Feature values for the given Auth Rule

        This only calculates the features for the active version.

        - VelocityLimit Rules calculates the current Velocity Feature data. This
          requires a `card_token` or `account_token` matching what the rule is Scoped
          to.
        - ConditionalAction Rules calculates the CARD*TRANSACTION_COUNT*\\** attributes on
          the rule. This requires a `card_token`

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return self._get(
            path_template("/v2/auth_rules/{auth_rule_token}/features", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_token": account_token,
                        "card_token": card_token,
                    },
                    v2_retrieve_features_params.V2RetrieveFeaturesParams,
                ),
            ),
            cast_to=V2RetrieveFeaturesResponse,
        )

    def retrieve_report(
        self,
        auth_rule_token: str,
        *,
        begin: Union[str, date],
        end: Union[str, date],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> V2RetrieveReportResponse:
        """
        Retrieves a performance report for an Auth rule containing daily statistics and
        evaluation outcomes.

        **Time Range Limitations:**

        - Reports are supported for the past 3 months only
        - Maximum interval length is 1 month
        - Report data is available only through the previous day in UTC (current day
          data is not available)

        The report provides daily statistics for both current and draft versions of the
        Auth rule, including approval, decline, and challenge counts along with sample
        events.

        Args:
          begin: Start date for the report

          end: End date for the report

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return self._get(
            path_template("/v2/auth_rules/{auth_rule_token}/report", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "begin": begin,
                        "end": end,
                    },
                    v2_retrieve_report_params.V2RetrieveReportParams,
                ),
            ),
            cast_to=V2RetrieveReportResponse,
        )

    def update_entities(
        self,
        auth_rule_token: str,
        *,
        add: AuthRuleEntitiesParam | Omit = omit,
        remove: AuthRuleEntitiesParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Adds entities to and removes entities from a V2 Auth rule's `include` and
        `exclude` lists

        To replace all of the rule's entities at once, provide `entities` to
        `PATCH /v2/auth_rules/{auth_rule_token}` instead.

        Args:
          add: Entities to add to the rule's `include` and `exclude` lists

          remove: Entities to remove from the rule's `include` and `exclude` lists

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return self._patch(
            path_template("/v2/auth_rules/{auth_rule_token}/entities", auth_rule_token=auth_rule_token),
            body=maybe_transform(
                {
                    "add": add,
                    "remove": remove,
                },
                v2_update_entities_params.V2UpdateEntitiesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AuthRule,
        )


class AsyncV2(AsyncAPIResource):
    @cached_property
    def backtests(self) -> AsyncBacktests:
        return AsyncBacktests(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncV2WithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/lithic-com/lithic-python#accessing-raw-response-data-eg-headers
        """
        return AsyncV2WithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncV2WithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/lithic-com/lithic-python#with_streaming_response
        """
        return AsyncV2WithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        entities: AuthRuleEntitiesParam,
        parameters: v2_create_params.RuleParameters,
        type: Literal["VELOCITY_LIMIT", "MERCHANT_LOCK", "CONDITIONAL_ACTION", "TYPESCRIPT_CODE", "OTHER"],
        event_stream: EventStream | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Creates a new V2 Auth rule in draft mode

        Args:
          entities: The entities an Auth Rule applies to (`include`) and does not apply to
              (`exclude`). An exclusion overrides an inclusion, so a card excluded here is
              skipped even when the program, its account or one of its tags is included.

              The rule's resulting entities must satisfy these constraints after any write:

              - `include` must contain at least one entity.
              - If `PROGRAM` is included, it must be the only included entity.
              - `PROGRAM` cannot be excluded.
              - An entity cannot appear in both `include` and `exclude`, or twice in the same
                list.
              - A rule can have at most 1,000 entities across `include` and `exclude`, not
                counting `PROGRAM`.
              - Entity types must be valid for the rule's event stream.
              - `CARD`, `ACCOUNT` and `BUSINESS_ACCOUNT` tokens must belong to your program.

          parameters: Parameters for the Auth Rule

          type: The type of Auth Rule. For certain rule types, this determines the event stream
              during which it will be evaluated. For rules that can be applied to one of
              several event streams, the effective one is defined by the separate
              `event_stream` field.

              - `VELOCITY_LIMIT`: AUTHORIZATION or ASA_FALLBACK_AUTHORIZATION event stream.
              - `MERCHANT_LOCK`: AUTHORIZATION event stream.
              - `CONDITIONAL_ACTION`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `TYPESCRIPT_CODE`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `OTHER`: A rule whose type is not exposed through this API. Rules of this type
                are read-only; `OTHER` cannot be used when creating a rule.

          event_stream: The event stream during which the rule will be evaluated.

          name: Auth Rule Name

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def create(
        self,
        *,
        parameters: v2_create_params.AccountLevelRuleParameters,
        type: Literal["VELOCITY_LIMIT", "MERCHANT_LOCK", "CONDITIONAL_ACTION", "TYPESCRIPT_CODE", "OTHER"],
        account_tokens: SequenceNotStr[str] | Omit = omit,
        business_account_tokens: SequenceNotStr[str] | Omit = omit,
        event_stream: EventStream | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Creates a new V2 Auth rule in draft mode

        Args:
          parameters: Parameters for the Auth Rule

          type: The type of Auth Rule. For certain rule types, this determines the event stream
              during which it will be evaluated. For rules that can be applied to one of
              several event streams, the effective one is defined by the separate
              `event_stream` field.

              - `VELOCITY_LIMIT`: AUTHORIZATION or ASA_FALLBACK_AUTHORIZATION event stream.
              - `MERCHANT_LOCK`: AUTHORIZATION event stream.
              - `CONDITIONAL_ACTION`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `TYPESCRIPT_CODE`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `OTHER`: A rule whose type is not exposed through this API. Rules of this type
                are read-only; `OTHER` cannot be used when creating a rule.

          account_tokens: Deprecated: Use `entities.include` with `ACCOUNT` entities instead.

              Account tokens to which the Auth Rule applies.

          business_account_tokens: Deprecated: Use `entities.include` with `BUSINESS_ACCOUNT` entities instead.

              Business Account tokens to which the Auth Rule applies.

          event_stream: The event stream during which the rule will be evaluated.

          name: Auth Rule Name

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def create(
        self,
        *,
        card_tokens: SequenceNotStr[str],
        parameters: v2_create_params.CardLevelRuleParameters,
        type: Literal["VELOCITY_LIMIT", "MERCHANT_LOCK", "CONDITIONAL_ACTION", "TYPESCRIPT_CODE", "OTHER"],
        event_stream: EventStream | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Creates a new V2 Auth rule in draft mode

        Args:
          card_tokens: Deprecated: Use `entities.include` with `CARD` entities instead.

              Card tokens to which the Auth Rule applies. Cards the rule applies to through a
              `CARD_TAG` entity are not listed.

          parameters: Parameters for the Auth Rule

          type: The type of Auth Rule. For certain rule types, this determines the event stream
              during which it will be evaluated. For rules that can be applied to one of
              several event streams, the effective one is defined by the separate
              `event_stream` field.

              - `VELOCITY_LIMIT`: AUTHORIZATION or ASA_FALLBACK_AUTHORIZATION event stream.
              - `MERCHANT_LOCK`: AUTHORIZATION event stream.
              - `CONDITIONAL_ACTION`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `TYPESCRIPT_CODE`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `OTHER`: A rule whose type is not exposed through this API. Rules of this type
                are read-only; `OTHER` cannot be used when creating a rule.

          event_stream: The event stream during which the rule will be evaluated.

          name: Auth Rule Name

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def create(
        self,
        *,
        parameters: v2_create_params.ProgramLevelRuleParameters,
        program_level: bool,
        type: Literal["VELOCITY_LIMIT", "MERCHANT_LOCK", "CONDITIONAL_ACTION", "TYPESCRIPT_CODE", "OTHER"],
        event_stream: EventStream | Omit = omit,
        excluded_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_business_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_card_tokens: SequenceNotStr[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Creates a new V2 Auth rule in draft mode

        Args:
          parameters: Parameters for the Auth Rule

          program_level: Deprecated: Use `entities.include` with a `PROGRAM` entity instead.

              Whether the Auth Rule applies to all authorizations on the card program.

          type: The type of Auth Rule. For certain rule types, this determines the event stream
              during which it will be evaluated. For rules that can be applied to one of
              several event streams, the effective one is defined by the separate
              `event_stream` field.

              - `VELOCITY_LIMIT`: AUTHORIZATION or ASA_FALLBACK_AUTHORIZATION event stream.
              - `MERCHANT_LOCK`: AUTHORIZATION event stream.
              - `CONDITIONAL_ACTION`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `TYPESCRIPT_CODE`: AUTHORIZATION, THREE_DS_AUTHENTICATION, TOKENIZATION,
                ACH_CREDIT_RECEIPT, ACH_DEBIT_RECEIPT, CARD_TRANSACTION_UPDATE,
                ACH_PAYMENT_UPDATE, or ASA_FALLBACK_AUTHORIZATION event stream.
              - `OTHER`: A rule whose type is not exposed through this API. Rules of this type
                are read-only; `OTHER` cannot be used when creating a rule.

          event_stream: The event stream during which the rule will be evaluated.

          excluded_account_tokens: Deprecated: Use `entities.exclude` with `ACCOUNT` entities instead.

              Account tokens to which the Auth Rule does not apply.

          excluded_business_account_tokens: Deprecated: Use `entities.exclude` with `BUSINESS_ACCOUNT` entities instead.

              Business account tokens to which the Auth Rule does not apply.

          excluded_card_tokens: Deprecated: Use `entities.exclude` with `CARD` entities instead.

              Card tokens to which the Auth Rule does not apply. Cards excluded through a
              `CARD_TAG` entity are not listed.

          name: Auth Rule Name

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @required_args(
        ["entities", "parameters", "type"],
        ["parameters", "type"],
        ["card_tokens", "parameters", "type"],
        ["parameters", "program_level", "type"],
    )
    async def create(
        self,
        *,
        entities: AuthRuleEntitiesParam | Omit = omit,
        parameters: v2_create_params.RuleParameters
        | v2_create_params.AccountLevelRuleParameters
        | v2_create_params.CardLevelRuleParameters
        | v2_create_params.ProgramLevelRuleParameters,
        type: Literal["VELOCITY_LIMIT", "MERCHANT_LOCK", "CONDITIONAL_ACTION", "TYPESCRIPT_CODE", "OTHER"],
        event_stream: EventStream | Omit = omit,
        name: Optional[str] | Omit = omit,
        account_tokens: SequenceNotStr[str] | Omit = omit,
        business_account_tokens: SequenceNotStr[str] | Omit = omit,
        card_tokens: SequenceNotStr[str] | Omit = omit,
        program_level: bool | Omit = omit,
        excluded_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_business_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_card_tokens: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        return await self._post(
            "/v2/auth_rules",
            body=await async_maybe_transform(
                {
                    "entities": entities,
                    "parameters": parameters,
                    "type": type,
                    "event_stream": event_stream,
                    "name": name,
                    "account_tokens": account_tokens,
                    "business_account_tokens": business_account_tokens,
                    "card_tokens": card_tokens,
                    "program_level": program_level,
                    "excluded_account_tokens": excluded_account_tokens,
                    "excluded_business_account_tokens": excluded_business_account_tokens,
                    "excluded_card_tokens": excluded_card_tokens,
                },
                v2_create_params.V2CreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AuthRule,
        )

    async def retrieve(
        self,
        auth_rule_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AuthRule:
        """
        Fetches a V2 Auth rule by its token

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return await self._get(
            path_template("/v2/auth_rules/{auth_rule_token}", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AuthRule,
        )

    @overload
    async def update(
        self,
        auth_rule_token: str,
        *,
        entities: AuthRuleEntitiesParam | Omit = omit,
        name: Optional[str] | Omit = omit,
        state: Literal["INACTIVE"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Updates a V2 Auth rule's properties

        If `entities` is provided, this will replace the rule's existing entities with
        the provided `include` and `exclude` lists. To change entities incrementally,
        use `PATCH /v2/auth_rules/{auth_rule_token}/entities` instead.

        Args:
          entities: The entities an Auth Rule applies to (`include`) and does not apply to
              (`exclude`). An exclusion overrides an inclusion, so a card excluded here is
              skipped even when the program, its account or one of its tags is included.

              The rule's resulting entities must satisfy these constraints after any write:

              - `include` must contain at least one entity.
              - If `PROGRAM` is included, it must be the only included entity.
              - `PROGRAM` cannot be excluded.
              - An entity cannot appear in both `include` and `exclude`, or twice in the same
                list.
              - A rule can have at most 1,000 entities across `include` and `exclude`, not
                counting `PROGRAM`.
              - Entity types must be valid for the rule's event stream.
              - `CARD`, `ACCOUNT` and `BUSINESS_ACCOUNT` tokens must belong to your program.

          name: Auth Rule Name

          state: The desired state of the Auth Rule.

              Note that only deactivating an Auth Rule through this endpoint is supported at
              this time. If you need to (re-)activate an Auth Rule the /promote endpoint
              should be used to promote a draft to the currently active version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def update(
        self,
        auth_rule_token: str,
        *,
        account_tokens: SequenceNotStr[str] | Omit = omit,
        business_account_tokens: SequenceNotStr[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        state: Literal["INACTIVE"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Updates a V2 Auth rule's properties

        If `entities` is provided, this will replace the rule's existing entities with
        the provided `include` and `exclude` lists. To change entities incrementally,
        use `PATCH /v2/auth_rules/{auth_rule_token}/entities` instead.

        Args:
          account_tokens: Deprecated: Use `entities.include` with `ACCOUNT` entities instead.

              Account tokens to which the Auth Rule applies.

          business_account_tokens: Deprecated: Use `entities.include` with `BUSINESS_ACCOUNT` entities instead.

              Business Account tokens to which the Auth Rule applies.

          name: Auth Rule Name

          state: The desired state of the Auth Rule.

              Note that only deactivating an Auth Rule through this endpoint is supported at
              this time. If you need to (re-)activate an Auth Rule the /promote endpoint
              should be used to promote a draft to the currently active version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def update(
        self,
        auth_rule_token: str,
        *,
        card_tokens: SequenceNotStr[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        state: Literal["INACTIVE"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Updates a V2 Auth rule's properties

        If `entities` is provided, this will replace the rule's existing entities with
        the provided `include` and `exclude` lists. To change entities incrementally,
        use `PATCH /v2/auth_rules/{auth_rule_token}/entities` instead.

        Args:
          card_tokens: Deprecated: Use `entities.include` with `CARD` entities instead.

              Card tokens to which the Auth Rule applies. Cards the rule applies to through a
              `CARD_TAG` entity are not listed.

          name: Auth Rule Name

          state: The desired state of the Auth Rule.

              Note that only deactivating an Auth Rule through this endpoint is supported at
              this time. If you need to (re-)activate an Auth Rule the /promote endpoint
              should be used to promote a draft to the currently active version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def update(
        self,
        auth_rule_token: str,
        *,
        excluded_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_business_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_card_tokens: SequenceNotStr[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        program_level: bool | Omit = omit,
        state: Literal["INACTIVE"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Updates a V2 Auth rule's properties

        If `entities` is provided, this will replace the rule's existing entities with
        the provided `include` and `exclude` lists. To change entities incrementally,
        use `PATCH /v2/auth_rules/{auth_rule_token}/entities` instead.

        Args:
          excluded_account_tokens: Deprecated: Use `entities.exclude` with `ACCOUNT` entities instead.

              Account tokens to which the Auth Rule does not apply.

          excluded_business_account_tokens: Deprecated: Use `entities.exclude` with `BUSINESS_ACCOUNT` entities instead.

              Business account tokens to which the Auth Rule does not apply.

          excluded_card_tokens: Deprecated: Use `entities.exclude` with `CARD` entities instead.

              Card tokens to which the Auth Rule does not apply. Cards excluded through a
              `CARD_TAG` entity are not listed.

          name: Auth Rule Name

          program_level: Deprecated: Use `entities.include` with a `PROGRAM` entity instead.

              Whether the Auth Rule applies to all authorizations on the card program.

          state: The desired state of the Auth Rule.

              Note that only deactivating an Auth Rule through this endpoint is supported at
              this time. If you need to (re-)activate an Auth Rule the /promote endpoint
              should be used to promote a draft to the currently active version.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    async def update(
        self,
        auth_rule_token: str,
        *,
        entities: AuthRuleEntitiesParam | Omit = omit,
        name: Optional[str] | Omit = omit,
        state: Literal["INACTIVE"] | Omit = omit,
        account_tokens: SequenceNotStr[str] | Omit = omit,
        business_account_tokens: SequenceNotStr[str] | Omit = omit,
        card_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_business_account_tokens: SequenceNotStr[str] | Omit = omit,
        excluded_card_tokens: SequenceNotStr[str] | Omit = omit,
        program_level: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return await self._patch(
            path_template("/v2/auth_rules/{auth_rule_token}", auth_rule_token=auth_rule_token),
            body=await async_maybe_transform(
                {
                    "entities": entities,
                    "name": name,
                    "state": state,
                    "account_tokens": account_tokens,
                    "business_account_tokens": business_account_tokens,
                    "card_tokens": card_tokens,
                    "excluded_account_tokens": excluded_account_tokens,
                    "excluded_business_account_tokens": excluded_business_account_tokens,
                    "excluded_card_tokens": excluded_card_tokens,
                    "program_level": program_level,
                },
                v2_update_params.V2UpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AuthRule,
        )

    def list(
        self,
        *,
        account_token: str | Omit = omit,
        business_account_token: str | Omit = omit,
        card_tags: Dict[str, str] | Omit = omit,
        card_token: str | Omit = omit,
        ending_before: str | Omit = omit,
        event_stream: EventStream | Omit = omit,
        event_streams: List[EventStream] | Omit = omit,
        page_size: int | Omit = omit,
        scope: Literal["PROGRAM", "ACCOUNT", "BUSINESS_ACCOUNT", "CARD", "ANY"] | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AuthRule, AsyncCursorPage[AuthRule]]:
        """
        Lists V2 Auth rules

        Args:
          account_token: Only return Auth Rules that are bound to the provided account token.

          business_account_token: Only return Auth Rules that are bound to the provided business account token.

          card_tags: Only return Auth Rules that would apply to a card carrying all of these tags,
              e.g. `card_tags[segment]=gold&card_tags[region]=eu`. Returns rules bound to any
              of the tags and leaves out rules that exclude one of them. Each key may be given
              once, with up to 10 keys. Cannot be combined with `card_token`, `account_token`
              or `business_account_token`.

          card_token: Only return Auth Rules that are bound to the provided card token.

          ending_before: A cursor representing an item's token before which a page of results should end.
              Used to retrieve the previous page of results before this item.

          event_stream: Deprecated: Use event_streams instead. Only return Auth rules that are executed
              during the provided event stream.

          event_streams: Only return Auth rules that are executed during any of the provided event
              streams. If event_streams and event_stream are specified, the values will be
              combined.

          page_size: Page size (for pagination).

          scope: Only return Auth Rules that are bound to the provided scope. When no token is
              provided, `CARD` also returns Auth Rules that include a `CARD_TAG` entity.

          starting_after: A cursor representing an item's token after which a page of results should
              begin. Used to retrieve the next page of results after this item.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v2/auth_rules",
            page=AsyncCursorPage[AuthRule],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_token": account_token,
                        "business_account_token": business_account_token,
                        "card_tags": card_tags,
                        "card_token": card_token,
                        "ending_before": ending_before,
                        "event_stream": event_stream,
                        "event_streams": event_streams,
                        "page_size": page_size,
                        "scope": scope,
                        "starting_after": starting_after,
                    },
                    v2_list_params.V2ListParams,
                ),
            ),
            model=AuthRule,
        )

    async def delete(
        self,
        auth_rule_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Deletes a V2 Auth rule

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return await self._delete(
            path_template("/v2/auth_rules/{auth_rule_token}", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def draft(
        self,
        auth_rule_token: str,
        *,
        parameters: Optional[v2_draft_params.Parameters] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Creates a new draft version of a rule that will be ran in shadow mode.

        This can also be utilized to reset the draft parameters, causing a draft version
        to no longer be ran in shadow mode.

        Args:
          parameters: Parameters for the Auth Rule

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return await self._post(
            path_template("/v2/auth_rules/{auth_rule_token}/draft", auth_rule_token=auth_rule_token),
            body=await async_maybe_transform({"parameters": parameters}, v2_draft_params.V2DraftParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AuthRule,
        )

    def list_results(
        self,
        *,
        auth_rule_token: str | Omit = omit,
        begin: Union[str, datetime] | Omit = omit,
        end: Union[str, datetime] | Omit = omit,
        ending_before: str | Omit = omit,
        event_token: str | Omit = omit,
        has_actions: bool | Omit = omit,
        page_size: int | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[V2ListResultsResponse, AsyncCursorPage[V2ListResultsResponse]]:
        """
        Lists Auth Rule evaluation results.

        **Limitations:**

        - Results are available for the past 3 months only
        - At least one filter (`event_token` or `auth_rule_token`) must be provided
        - When filtering by `event_token`, pagination is not supported

        Args:
          auth_rule_token: Filter by Auth Rule token

          begin: Date string in RFC 3339 format. Only events evaluated on or after the specified
              time will be included. UTC time zone.

          end: Date string in RFC 3339 format. Only events evaluated before the specified time
              will be included. UTC time zone.

          ending_before: A cursor representing an item's token before which a page of results should end.
              Used to retrieve the previous page of results before this item.

          event_token: Filter by event token

          has_actions: Filter by whether the rule evaluation produced any actions. When not provided,
              all results are returned.

          page_size: Page size (for pagination).

          starting_after: A cursor representing an item's token after which a page of results should
              begin. Used to retrieve the next page of results after this item.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v2/auth_rules/results",
            page=AsyncCursorPage[V2ListResultsResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "auth_rule_token": auth_rule_token,
                        "begin": begin,
                        "end": end,
                        "ending_before": ending_before,
                        "event_token": event_token,
                        "has_actions": has_actions,
                        "page_size": page_size,
                        "starting_after": starting_after,
                    },
                    v2_list_results_params.V2ListResultsParams,
                ),
            ),
            model=cast(Any, V2ListResultsResponse),  # Union types cannot be passed in as arguments in the type system
        )

    async def list_versions(
        self,
        auth_rule_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> V2ListVersionsResponse:
        """
        Returns all versions of an auth rule, sorted by version number descending
        (newest first).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return await self._get(
            path_template("/v2/auth_rules/{auth_rule_token}/versions", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=V2ListVersionsResponse,
        )

    async def promote(
        self,
        auth_rule_token: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Promotes the draft version of an Auth rule to the currently active version such
        that it is enforced in the respective stream.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return await self._post(
            path_template("/v2/auth_rules/{auth_rule_token}/promote", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AuthRule,
        )

    async def retrieve_features(
        self,
        auth_rule_token: str,
        *,
        account_token: str | Omit = omit,
        card_token: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> V2RetrieveFeaturesResponse:
        """
        Fetches the current calculated Feature values for the given Auth Rule

        This only calculates the features for the active version.

        - VelocityLimit Rules calculates the current Velocity Feature data. This
          requires a `card_token` or `account_token` matching what the rule is Scoped
          to.
        - ConditionalAction Rules calculates the CARD*TRANSACTION_COUNT*\\** attributes on
          the rule. This requires a `card_token`

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return await self._get(
            path_template("/v2/auth_rules/{auth_rule_token}/features", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "account_token": account_token,
                        "card_token": card_token,
                    },
                    v2_retrieve_features_params.V2RetrieveFeaturesParams,
                ),
            ),
            cast_to=V2RetrieveFeaturesResponse,
        )

    async def retrieve_report(
        self,
        auth_rule_token: str,
        *,
        begin: Union[str, date],
        end: Union[str, date],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> V2RetrieveReportResponse:
        """
        Retrieves a performance report for an Auth rule containing daily statistics and
        evaluation outcomes.

        **Time Range Limitations:**

        - Reports are supported for the past 3 months only
        - Maximum interval length is 1 month
        - Report data is available only through the previous day in UTC (current day
          data is not available)

        The report provides daily statistics for both current and draft versions of the
        Auth rule, including approval, decline, and challenge counts along with sample
        events.

        Args:
          begin: Start date for the report

          end: End date for the report

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return await self._get(
            path_template("/v2/auth_rules/{auth_rule_token}/report", auth_rule_token=auth_rule_token),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "begin": begin,
                        "end": end,
                    },
                    v2_retrieve_report_params.V2RetrieveReportParams,
                ),
            ),
            cast_to=V2RetrieveReportResponse,
        )

    async def update_entities(
        self,
        auth_rule_token: str,
        *,
        add: AuthRuleEntitiesParam | Omit = omit,
        remove: AuthRuleEntitiesParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AuthRule:
        """
        Adds entities to and removes entities from a V2 Auth rule's `include` and
        `exclude` lists

        To replace all of the rule's entities at once, provide `entities` to
        `PATCH /v2/auth_rules/{auth_rule_token}` instead.

        Args:
          add: Entities to add to the rule's `include` and `exclude` lists

          remove: Entities to remove from the rule's `include` and `exclude` lists

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not auth_rule_token:
            raise ValueError(f"Expected a non-empty value for `auth_rule_token` but received {auth_rule_token!r}")
        return await self._patch(
            path_template("/v2/auth_rules/{auth_rule_token}/entities", auth_rule_token=auth_rule_token),
            body=await async_maybe_transform(
                {
                    "add": add,
                    "remove": remove,
                },
                v2_update_entities_params.V2UpdateEntitiesParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AuthRule,
        )


class V2WithRawResponse:
    def __init__(self, v2: V2) -> None:
        self._v2 = v2

        self.create = _legacy_response.to_raw_response_wrapper(
            v2.create,
        )
        self.retrieve = _legacy_response.to_raw_response_wrapper(
            v2.retrieve,
        )
        self.update = _legacy_response.to_raw_response_wrapper(
            v2.update,
        )
        self.list = _legacy_response.to_raw_response_wrapper(
            v2.list,
        )
        self.delete = _legacy_response.to_raw_response_wrapper(
            v2.delete,
        )
        self.draft = _legacy_response.to_raw_response_wrapper(
            v2.draft,
        )
        self.list_results = _legacy_response.to_raw_response_wrapper(
            v2.list_results,
        )
        self.list_versions = _legacy_response.to_raw_response_wrapper(
            v2.list_versions,
        )
        self.promote = _legacy_response.to_raw_response_wrapper(
            v2.promote,
        )
        self.retrieve_features = _legacy_response.to_raw_response_wrapper(
            v2.retrieve_features,
        )
        self.retrieve_report = _legacy_response.to_raw_response_wrapper(
            v2.retrieve_report,
        )
        self.update_entities = _legacy_response.to_raw_response_wrapper(
            v2.update_entities,
        )

    @cached_property
    def backtests(self) -> BacktestsWithRawResponse:
        return BacktestsWithRawResponse(self._v2.backtests)


class AsyncV2WithRawResponse:
    def __init__(self, v2: AsyncV2) -> None:
        self._v2 = v2

        self.create = _legacy_response.async_to_raw_response_wrapper(
            v2.create,
        )
        self.retrieve = _legacy_response.async_to_raw_response_wrapper(
            v2.retrieve,
        )
        self.update = _legacy_response.async_to_raw_response_wrapper(
            v2.update,
        )
        self.list = _legacy_response.async_to_raw_response_wrapper(
            v2.list,
        )
        self.delete = _legacy_response.async_to_raw_response_wrapper(
            v2.delete,
        )
        self.draft = _legacy_response.async_to_raw_response_wrapper(
            v2.draft,
        )
        self.list_results = _legacy_response.async_to_raw_response_wrapper(
            v2.list_results,
        )
        self.list_versions = _legacy_response.async_to_raw_response_wrapper(
            v2.list_versions,
        )
        self.promote = _legacy_response.async_to_raw_response_wrapper(
            v2.promote,
        )
        self.retrieve_features = _legacy_response.async_to_raw_response_wrapper(
            v2.retrieve_features,
        )
        self.retrieve_report = _legacy_response.async_to_raw_response_wrapper(
            v2.retrieve_report,
        )
        self.update_entities = _legacy_response.async_to_raw_response_wrapper(
            v2.update_entities,
        )

    @cached_property
    def backtests(self) -> AsyncBacktestsWithRawResponse:
        return AsyncBacktestsWithRawResponse(self._v2.backtests)


class V2WithStreamingResponse:
    def __init__(self, v2: V2) -> None:
        self._v2 = v2

        self.create = to_streamed_response_wrapper(
            v2.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            v2.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            v2.update,
        )
        self.list = to_streamed_response_wrapper(
            v2.list,
        )
        self.delete = to_streamed_response_wrapper(
            v2.delete,
        )
        self.draft = to_streamed_response_wrapper(
            v2.draft,
        )
        self.list_results = to_streamed_response_wrapper(
            v2.list_results,
        )
        self.list_versions = to_streamed_response_wrapper(
            v2.list_versions,
        )
        self.promote = to_streamed_response_wrapper(
            v2.promote,
        )
        self.retrieve_features = to_streamed_response_wrapper(
            v2.retrieve_features,
        )
        self.retrieve_report = to_streamed_response_wrapper(
            v2.retrieve_report,
        )
        self.update_entities = to_streamed_response_wrapper(
            v2.update_entities,
        )

    @cached_property
    def backtests(self) -> BacktestsWithStreamingResponse:
        return BacktestsWithStreamingResponse(self._v2.backtests)


class AsyncV2WithStreamingResponse:
    def __init__(self, v2: AsyncV2) -> None:
        self._v2 = v2

        self.create = async_to_streamed_response_wrapper(
            v2.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            v2.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            v2.update,
        )
        self.list = async_to_streamed_response_wrapper(
            v2.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            v2.delete,
        )
        self.draft = async_to_streamed_response_wrapper(
            v2.draft,
        )
        self.list_results = async_to_streamed_response_wrapper(
            v2.list_results,
        )
        self.list_versions = async_to_streamed_response_wrapper(
            v2.list_versions,
        )
        self.promote = async_to_streamed_response_wrapper(
            v2.promote,
        )
        self.retrieve_features = async_to_streamed_response_wrapper(
            v2.retrieve_features,
        )
        self.retrieve_report = async_to_streamed_response_wrapper(
            v2.retrieve_report,
        )
        self.update_entities = async_to_streamed_response_wrapper(
            v2.update_entities,
        )

    @cached_property
    def backtests(self) -> AsyncBacktestsWithStreamingResponse:
        return AsyncBacktestsWithStreamingResponse(self._v2.backtests)
