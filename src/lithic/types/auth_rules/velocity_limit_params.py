# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .velocity_limit_period import VelocityLimitPeriod
from .velocity_limit_filters import VelocityLimitFilters

__all__ = ["VelocityLimitParams"]


class VelocityLimitParams(BaseModel):
    period: VelocityLimitPeriod
    """Velocity over the current day since 00:00 / 12 AM in Eastern Time"""

    scope: Literal["CARD", "ACCOUNT", "PROGRAM"]
    """The scope the velocity is calculated for

    `PROGRAM` counts every transaction in the program. Velocity limit rules accept
    it only on the ASA_FALLBACK_AUTHORIZATION event stream, with a period of at most
    one day.
    """

    filters: Optional[VelocityLimitFilters] = None
    """
    Tags are set after a transaction is decided, so `include_tags` and
    `exclude_tags` don't filter the transaction being evaluated.
    """

    limit_amount: Optional[int] = None
    """
    The maximum amount of spend velocity allowed in the period in minor units (the
    smallest unit of a currency, e.g. cents for USD). Transactions exceeding this
    limit will be declined.
    """

    limit_cash_amount: Optional[int] = None
    """
    The maximum amount of cash spend velocity allowed in the period in minor units
    (the smallest unit of a currency, e.g. cents for USD). Cash spend covers ATM
    withdrawals, cash disbursements, and purchases with cashback. Transactions
    exceeding this limit will be declined.
    """

    limit_cash_count: Optional[int] = None
    """
    The number of cash spend velocity impacting transactions may not exceed this
    limit in the period. Transactions exceeding this limit will be declined. A cash
    velocity impacting transaction is an ATM withdrawal, cash disbursement, or
    purchase with cashback that has been authorized, and optionally settled, or a
    force post (a transaction that settled without prior authorization).
    """

    limit_count: Optional[int] = None
    """
    The number of spend velocity impacting transactions may not exceed this limit in
    the period. Transactions exceeding this limit will be declined. A spend velocity
    impacting transaction is a transaction that has been authorized, and optionally
    settled, or a force post (a transaction that settled without prior
    authorization).
    """
