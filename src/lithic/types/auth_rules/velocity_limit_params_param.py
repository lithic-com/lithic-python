# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

from .velocity_limit_period_param import VelocityLimitPeriodParam
from .velocity_limit_filters_param import VelocityLimitFiltersParam

__all__ = ["VelocityLimitParamsParam"]


class VelocityLimitParamsParam(TypedDict, total=False):
    period: Required[VelocityLimitPeriodParam]
    """Velocity over the current day since 00:00 / 12 AM in Eastern Time"""

    scope: Required[Literal["CARD", "ACCOUNT", "PROGRAM"]]
    """The scope the velocity is calculated for

    `PROGRAM` counts every transaction in the program. Velocity limit rules accept
    it only on the ASA_FALLBACK_AUTHORIZATION event stream, with a period of at most
    one day.
    """

    filters: VelocityLimitFiltersParam
    """
    Tags are set after a transaction is decided, so `include_tags` and
    `exclude_tags` don't filter the transaction being evaluated.
    """

    limit_amount: Optional[int]
    """
    The maximum amount of spend velocity allowed in the period in minor units (the
    smallest unit of a currency, e.g. cents for USD). Transactions exceeding this
    limit will be declined.
    """

    limit_cash_amount: Optional[int]
    """
    The maximum amount of cash spend velocity allowed in the period in minor units
    (the smallest unit of a currency, e.g. cents for USD). Cash spend covers ATM
    withdrawals, cash disbursements, and purchases with cashback. Transactions
    exceeding this limit will be declined.
    """

    limit_cash_count: Optional[int]
    """
    The number of cash spend velocity impacting transactions may not exceed this
    limit in the period. Transactions exceeding this limit will be declined. A cash
    velocity impacting transaction is an ATM withdrawal, cash disbursement, or
    purchase with cashback that has been authorized, and optionally settled, or a
    force post (a transaction that settled without prior authorization).
    """

    limit_count: Optional[int]
    """
    The number of spend velocity impacting transactions may not exceed this limit in
    the period. Transactions exceeding this limit will be declined. A spend velocity
    impacting transaction is a transaction that has been authorized, and optionally
    settled, or a force post (a transaction that settled without prior
    authorization).
    """
