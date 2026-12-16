# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from .shared import merchant
from .._models import BaseModel
from .token_info import TokenInfo
from .shared.currency import Currency
from .cardholder_authentication import CardholderAuthentication

__all__ = [
    "Transaction",
    "Amounts",
    "AmountsCardholder",
    "AmountsHold",
    "AmountsMerchant",
    "AmountsSettlement",
    "Avs",
    "Merchant",
    "Pos",
    "PosEntryMode",
    "PosTerminal",
    "ServiceLocation",
    "Event",
    "EventAmounts",
    "EventAmountsCardholder",
    "EventAmountsMerchant",
    "EventAmountsSettlement",
    "EventNetworkInfo",
    "EventNetworkInfoAcquirer",
    "EventNetworkInfoAmex",
    "EventNetworkInfoMastercard",
    "EventNetworkInfoVisa",
    "EventRuleResult",
    "EventNetworkSpecificData",
    "EventNetworkSpecificDataMastercard",
    "EventNetworkSpecificDataMastercardOnBehalfServiceResult",
    "EventNetworkSpecificDataVisa",
]


class AmountsCardholder(BaseModel):
    amount: int
    """
    The estimated settled amount of the transaction in the cardholder billing
    currency.
    """

    conversion_rate: str
    """
    The exchange rate used to convert the merchant amount to the cardholder billing
    amount.
    """

    currency: Currency
    """3-character alphabetic ISO 4217 currency"""


class AmountsHold(BaseModel):
    amount: int
    """The pending amount of the transaction in the anticipated settlement currency."""

    currency: Currency
    """3-character alphabetic ISO 4217 currency"""


class AmountsMerchant(BaseModel):
    amount: int
    """The settled amount of the transaction in the merchant currency."""

    currency: Currency
    """3-character alphabetic ISO 4217 currency"""


class AmountsSettlement(BaseModel):
    amount: int
    """The settled amount of the transaction in the settlement currency."""

    currency: Currency
    """3-character alphabetic ISO 4217 currency"""


class Amounts(BaseModel):
    cardholder: AmountsCardholder

    hold: AmountsHold

    merchant: AmountsMerchant

    settlement: AmountsSettlement


class Avs(BaseModel):
    address: str
    """Cardholder address"""

    zipcode: str
    """Cardholder ZIP code"""


class Merchant(merchant.Merchant):
    """Merchant information including full location details."""

    phone_number: Optional[str] = None
    """Phone number of card acceptor."""

    postal_code: Optional[str] = None
    """Postal code of card acceptor."""

    street_address: Optional[str] = None
    """Street address of card acceptor."""


class PosEntryMode(BaseModel):
    card: Literal["NOT_PRESENT", "PREAUTHORIZED", "PRESENT", "UNKNOWN"]
    """Card presence indicator"""

    cardholder: Literal[
        "DEFERRED_BILLING",
        "ELECTRONIC_ORDER",
        "INSTALLMENT",
        "MAIL_ORDER",
        "NOT_PRESENT",
        "PREAUTHORIZED",
        "PRESENT",
        "REOCCURRING",
        "TELEPHONE_ORDER",
        "UNKNOWN",
    ]
    """Cardholder presence indicator"""

    pan: Literal[
        "AUTO_ENTRY",
        "BAR_CODE",
        "CONTACTLESS",
        "CREDENTIAL_ON_FILE",
        "ECOMMERCE",
        "ERROR_KEYED",
        "ERROR_MAGNETIC_STRIPE",
        "ICC",
        "KEY_ENTERED",
        "MAGNETIC_STRIPE",
        "MANUAL",
        "OCR",
        "SECURE_CARDLESS",
        "UNKNOWN",
        "UNSPECIFIED",
    ]
    """Method of entry for the PAN"""

    pin_entered: bool
    """Indicates whether the cardholder entered the PIN. True if the PIN was entered."""


class PosTerminal(BaseModel):
    attended: bool
    """True if a clerk is present at the sale."""

    card_retention_capable: bool
    """True if the terminal is capable of retaining the card."""

    on_premise: bool
    """True if the sale was made at the place of business (vs. mobile)."""

    operator: Literal["ADMINISTRATIVE", "CARDHOLDER", "CARD_ACCEPTOR", "UNKNOWN"]
    """The person that is designated to swipe the card"""

    partial_approval_capable: bool
    """True if the terminal is capable of partial approval.

    Partial approval is when part of a transaction is approved and another payment
    must be used for the remainder. Example scenario: A $40 transaction is attempted
    on a prepaid card with a $25 balance. If partial approval is enabled, $25 can be
    authorized, at which point the POS will prompt the user for an additional
    payment of $15.
    """

    pin_capability: Literal["CAPABLE", "INOPERATIVE", "NOT_CAPABLE", "UNSPECIFIED"]
    """Status of whether the POS is able to accept PINs"""

    type: Literal[
        "ADMINISTRATIVE",
        "ATM",
        "AUTHORIZATION",
        "COUPON_MACHINE",
        "DIAL_TERMINAL",
        "ECOMMERCE",
        "ECR",
        "FUEL_MACHINE",
        "HOME_TERMINAL",
        "MICR",
        "OFF_PREMISE",
        "PAYMENT",
        "PDA",
        "PHONE",
        "POINT",
        "POS_TERMINAL",
        "PUBLIC_UTILITY",
        "SELF_SERVICE",
        "TELEVISION",
        "TELLER",
        "TRAVELERS_CHECK_MACHINE",
        "VENDING",
        "VOICE",
        "UNKNOWN",
    ]
    """POS Type"""

    acceptor_terminal_id: Optional[str] = None
    """
    Uniquely identifies a terminal at the card acceptor location of acquiring
    institutions or merchant POS Systems
    """


class Pos(BaseModel):
    """Point of sale data for the transaction.

    Null when no point of sale data is available, such as clearing-only records that never went through authorization
    """

    entry_mode: PosEntryMode

    terminal: PosTerminal


class ServiceLocation(BaseModel):
    """
    Where the cardholder received the service, when different from the card acceptor location. This is populated from network data elements such as Mastercard DE-122 SE1 SF9-14 and Visa F34 DS02.
    """

    city: Optional[str] = None
    """City of service location."""

    country: Optional[str] = None
    """Country code of service location, ISO 3166-1 alpha-3."""

    postal_code: Optional[str] = None
    """Postal code of service location."""

    state: Optional[str] = None
    """State/province code of service location, ISO 3166-2."""

    street_address: Optional[str] = None
    """Street address of service location."""


class EventAmountsCardholder(BaseModel):
    amount: int
    """Amount of the event in the cardholder billing currency."""

    conversion_rate: str
    """
    Exchange rate used to convert the merchant amount to the cardholder billing
    amount.
    """

    currency: Currency
    """3-character alphabetic ISO 4217 currency"""


class EventAmountsMerchant(BaseModel):
    amount: int
    """Amount of the event in the merchant currency."""

    currency: Currency
    """3-character alphabetic ISO 4217 currency"""


class EventAmountsSettlement(BaseModel):
    amount: int
    """Amount of the event, if it is financial, in the settlement currency.

    Non-financial events do not contain this amount because they do not move funds.
    """

    conversion_rate: str
    """Exchange rate used to convert the merchant amount to the settlement amount."""

    currency: Currency
    """3-character alphabetic ISO 4217 currency"""


class EventAmounts(BaseModel):
    cardholder: EventAmountsCardholder

    merchant: EventAmountsMerchant

    settlement: Optional[EventAmountsSettlement] = None


class EventNetworkInfoAcquirer(BaseModel):
    acquirer_reference_number: Optional[str] = None
    """
    Identifier assigned by the acquirer, applicable to dual-message transactions
    only. The acquirer reference number (ARN) is only populated once a transaction
    has been cleared, and it is not available in all transactions (such as automated
    fuel dispenser transactions). A single transaction can contain multiple ARNs if
    the merchant sends multiple clearings.
    """

    retrieval_reference_number: Optional[str] = None
    """Identifier assigned by the acquirer."""


class EventNetworkInfoAmex(BaseModel):
    original_transaction_id: Optional[str] = None
    """Identifier assigned by American Express.

    Matches the `transaction_id` of a prior related event. May be populated in
    incremental authorizations (authorization requests that augment a previously
    authorized amount), authorization advices, financial authorizations, and
    clearings.
    """

    transaction_id: Optional[str] = None
    """
    Identifier assigned by American Express to link original messages to subsequent
    messages. Guaranteed by American Express to be unique for each original
    authorization and financial authorization.
    """


class EventNetworkInfoMastercard(BaseModel):
    banknet_reference_number: Optional[str] = None
    """Identifier assigned by Mastercard.

    Guaranteed by Mastercard to be unique for any transaction within a specific
    financial network on any processing day.
    """

    original_banknet_reference_number: Optional[str] = None
    """Identifier assigned by Mastercard.

    Matches the `banknet_reference_number` of a prior related event. May be
    populated in authorization reversals, incremental authorizations (authorization
    requests that augment a previously authorized amount), automated fuel dispenser
    authorization advices and clearings, and financial authorizations. If the
    original banknet reference number contains all zeroes, then no actual reference
    number could be found by the network or acquirer. If Mastercard converts a
    transaction from dual-message to single-message, such as for certain ATM
    transactions, it will populate the original banknet reference number in the
    resulting financial authorization with the banknet reference number of the
    initial authorization, which Lithic does not receive.
    """

    original_switch_serial_number: Optional[str] = None
    """Identifier assigned by Mastercard.

    Matches the `switch_serial_number` of a prior related event. May be populated in
    returns and return reversals. Applicable to single-message transactions only.
    """

    switch_serial_number: Optional[str] = None
    """
    Identifier assigned by Mastercard, applicable to single-message transactions
    only.
    """


class EventNetworkInfoVisa(BaseModel):
    original_transaction_id: Optional[str] = None
    """Identifier assigned by Visa.

    Matches the `transaction_id` of a prior related event. May be populated in
    incremental authorizations (authorization requests that augment a previously
    authorized amount), authorization advices, financial authorizations, and
    clearings.
    """

    transaction_id: Optional[str] = None
    """Identifier assigned by Visa to link original messages to subsequent messages.

    Guaranteed by Visa to be unique for each original authorization and financial
    authorization.
    """


class EventNetworkInfo(BaseModel):
    """Information provided by the card network in each event.

    This includes common identifiers shared between you, Lithic, the card network and in some cases the acquirer. These identifiers often link together events within the same transaction lifecycle and can be used to locate a particular transaction, such as during processing of disputes. Not all fields are available in all events, and the presence of these fields is dependent on the card network and the event type. If the field is populated by the network, we will pass it through as is unless otherwise specified. Please consult the official network documentation for more details about these fields and how to use them.
    """

    acquirer: Optional[EventNetworkInfoAcquirer] = None

    amex: Optional[EventNetworkInfoAmex] = None

    mastercard: Optional[EventNetworkInfoMastercard] = None

    visa: Optional[EventNetworkInfoVisa] = None


class EventRuleResult(BaseModel):
    auth_rule_token: Optional[str] = None
    """The Auth Rule Token associated with the rule.

    If this is set to null, then the result was not associated with a
    customer-configured Auth Rule. This may happen in cases where a transaction is
    declined due to a Lithic-configured security or compliance rule, for example.
    """

    explanation: Optional[str] = None
    """A human-readable explanation of the rule's result, if the rule provided one."""

    name: Optional[str] = None
    """The name for the rule, if any was configured."""

    result: Literal[
        "ACCOUNT_DAILY_SPEND_LIMIT_EXCEEDED",
        "ACCOUNT_DELINQUENT",
        "ACCOUNT_INACTIVE",
        "ACCOUNT_LIFETIME_SPEND_LIMIT_EXCEEDED",
        "ACCOUNT_MONTHLY_SPEND_LIMIT_EXCEEDED",
        "ACCOUNT_PAUSED",
        "ACCOUNT_UNDER_REVIEW",
        "ADDRESS_INCORRECT",
        "APPROVED",
        "AUTH_RULE_ALLOWED_COUNTRY",
        "AUTH_RULE_ALLOWED_MCC",
        "AUTH_RULE_BLOCKED_COUNTRY",
        "AUTH_RULE_BLOCKED_MCC",
        "AUTH_RULE",
        "CARD_CLOSED",
        "CARD_CRYPTOGRAM_VALIDATION_FAILURE",
        "CARD_EXPIRED",
        "CARD_EXPIRY_DATE_INCORRECT",
        "CARD_INVALID",
        "CARD_NOT_ACTIVATED",
        "CARD_PAUSED",
        "CARD_PIN_INCORRECT",
        "CARD_RESTRICTED",
        "CARD_SECURITY_CODE_INCORRECT",
        "CARD_SPEND_LIMIT_EXCEEDED",
        "CONTACT_CARD_ISSUER",
        "CUSTOMER_ASA_TIMEOUT",
        "CUSTOM_ASA_RESULT",
        "DECLINED",
        "DO_NOT_HONOR",
        "DRIVER_NUMBER_INVALID",
        "FORMAT_ERROR",
        "INSUFFICIENT_FUNDING_SOURCE_BALANCE",
        "INSUFFICIENT_FUNDS",
        "LITHIC_SYSTEM_ERROR",
        "LITHIC_SYSTEM_RATE_LIMIT",
        "MALFORMED_ASA_RESPONSE",
        "MERCHANT_INVALID",
        "MERCHANT_LOCKED_CARD_ATTEMPTED_ELSEWHERE",
        "MERCHANT_NOT_PERMITTED",
        "OVER_REVERSAL_ATTEMPTED",
        "PIN_BLOCKED",
        "PROGRAM_CARD_SPEND_LIMIT_EXCEEDED",
        "PROGRAM_SUSPENDED",
        "PROGRAM_USAGE_RESTRICTION",
        "REVERSAL_UNMATCHED",
        "SCA_REQUIRED",
        "SECURITY_VIOLATION",
        "SINGLE_USE_CARD_REATTEMPTED",
        "SUSPECTED_FRAUD",
        "TRANSACTION_INVALID",
        "TRANSACTION_NOT_PERMITTED_TO_ACQUIRER_OR_TERMINAL",
        "TRANSACTION_NOT_PERMITTED_TO_ISSUER_OR_CARDHOLDER",
        "TRANSACTION_PREVIOUSLY_COMPLETED",
        "UNAUTHORIZED_MERCHANT",
        "VEHICLE_NUMBER_INVALID",
        "CARDHOLDER_CHALLENGED",
        "CARDHOLDER_CHALLENGE_FAILED",
        "PARTIALLY_APPROVED",
        "HOLD_ADJUSTED",
    ]
    """The rule's outcome.

    `APPROVED` when the rule approved, `PARTIALLY_APPROVED` when it approved part of
    the amount, `HOLD_ADJUSTED` when it adjusted the hold, and otherwise the
    detailed_result of its challenge or decline. `PARTIALLY_APPROVED` and
    `HOLD_ADJUSTED` only appear here; the event itself reports `APPROVED`.
    """


class EventNetworkSpecificDataMastercardOnBehalfServiceResult(BaseModel):
    result_1: str
    """Indicates the results of the service processing."""

    result_2: str
    """Identifies the results of the service processing."""

    service: str
    """Indicates the service performed on the transaction."""


class EventNetworkSpecificDataMastercard(BaseModel):
    ecommerce_security_level_indicator: Optional[str] = None
    """Indicates the electronic commerce security level and UCAF collection."""

    on_behalf_service_result: Optional[List[EventNetworkSpecificDataMastercardOnBehalfServiceResult]] = None
    """The On-behalf Service performed on the transaction and the results.

    Contains all applicable, on-behalf service results that were performed on a
    given transaction.
    """

    transaction_type_identifier: Optional[str] = None
    """Indicates the type of additional transaction purpose."""


class EventNetworkSpecificDataVisa(BaseModel):
    business_application_identifier: Optional[str] = None
    """
    Identifies the purpose or category of a transaction, used to classify and
    process transactions according to Visa’s rules.
    """


class EventNetworkSpecificData(BaseModel):
    mastercard: EventNetworkSpecificDataMastercard

    visa: EventNetworkSpecificDataVisa


class Event(BaseModel):
    token: str
    """Transaction event identifier."""

    amount: int
    """Amount of the event in the settlement currency."""

    amounts: EventAmounts

    created: datetime
    """RFC 3339 date and time this event entered the system. UTC time zone."""

    decision_made_by: Optional[Literal["CUSTOMER_ENDPOINT", "CUSTOMER_RULES", "LITHIC_RULES", "ASA_FALLBACK_RULES"]] = (
        None
    )
    """Who decided this authorization.

    Null when the event carries no authorization decision.

    - `CUSTOMER_ENDPOINT`: your ASA endpoint. This includes a decline because your
      endpoint did not return a decision and ASA fallback rules did not decide.
    - `CUSTOMER_RULES`: one of your Auth Rules.
    - `LITHIC_RULES`: Lithic, for example an account or card state check, a
      Lithic-managed rule, or an approval with no ASA endpoint and no rule that
      declined or challenged.
    - `ASA_FALLBACK_RULES`: ASA fallback rules, because a decision could not be
      obtained from your ASA endpoint. `detailed_results` also includes the ASA
      failure that triggered fallback, for example
      `["APPROVED", "CUSTOMER_ASA_TIMEOUT"]` or
      `["AUTH_RULE", "CUSTOMER_ASA_TIMEOUT"]`.
    """

    detailed_results: List[
        Literal[
            "ACCOUNT_DAILY_SPEND_LIMIT_EXCEEDED",
            "ACCOUNT_DELINQUENT",
            "ACCOUNT_INACTIVE",
            "ACCOUNT_LIFETIME_SPEND_LIMIT_EXCEEDED",
            "ACCOUNT_MONTHLY_SPEND_LIMIT_EXCEEDED",
            "ACCOUNT_PAUSED",
            "ACCOUNT_UNDER_REVIEW",
            "ADDRESS_INCORRECT",
            "APPROVED",
            "AUTH_RULE_ALLOWED_COUNTRY",
            "AUTH_RULE_ALLOWED_MCC",
            "AUTH_RULE_BLOCKED_COUNTRY",
            "AUTH_RULE_BLOCKED_MCC",
            "AUTH_RULE",
            "CARD_CLOSED",
            "CARD_CRYPTOGRAM_VALIDATION_FAILURE",
            "CARD_EXPIRED",
            "CARD_EXPIRY_DATE_INCORRECT",
            "CARD_INVALID",
            "CARD_NOT_ACTIVATED",
            "CARD_PAUSED",
            "CARD_PIN_INCORRECT",
            "CARD_RESTRICTED",
            "CARD_SECURITY_CODE_INCORRECT",
            "CARD_SPEND_LIMIT_EXCEEDED",
            "CONTACT_CARD_ISSUER",
            "CUSTOMER_ASA_TIMEOUT",
            "CUSTOM_ASA_RESULT",
            "DECLINED",
            "DO_NOT_HONOR",
            "DRIVER_NUMBER_INVALID",
            "FORMAT_ERROR",
            "INSUFFICIENT_FUNDING_SOURCE_BALANCE",
            "INSUFFICIENT_FUNDS",
            "LITHIC_SYSTEM_ERROR",
            "LITHIC_SYSTEM_RATE_LIMIT",
            "MALFORMED_ASA_RESPONSE",
            "MERCHANT_INVALID",
            "MERCHANT_LOCKED_CARD_ATTEMPTED_ELSEWHERE",
            "MERCHANT_NOT_PERMITTED",
            "OVER_REVERSAL_ATTEMPTED",
            "PIN_BLOCKED",
            "PROGRAM_CARD_SPEND_LIMIT_EXCEEDED",
            "PROGRAM_SUSPENDED",
            "PROGRAM_USAGE_RESTRICTION",
            "REVERSAL_UNMATCHED",
            "SCA_REQUIRED",
            "SECURITY_VIOLATION",
            "SINGLE_USE_CARD_REATTEMPTED",
            "SUSPECTED_FRAUD",
            "TRANSACTION_INVALID",
            "TRANSACTION_NOT_PERMITTED_TO_ACQUIRER_OR_TERMINAL",
            "TRANSACTION_NOT_PERMITTED_TO_ISSUER_OR_CARDHOLDER",
            "TRANSACTION_PREVIOUSLY_COMPLETED",
            "UNAUTHORIZED_MERCHANT",
            "VEHICLE_NUMBER_INVALID",
            "CARDHOLDER_CHALLENGED",
            "CARDHOLDER_CHALLENGE_FAILED",
        ]
    ]

    effective_polarity: Literal["CREDIT", "DEBIT"]
    """Indicates whether the transaction event is a credit or debit to the account."""

    network_info: Optional[EventNetworkInfo] = None
    """Information provided by the card network in each event.

    This includes common identifiers shared between you, Lithic, the card network
    and in some cases the acquirer. These identifiers often link together events
    within the same transaction lifecycle and can be used to locate a particular
    transaction, such as during processing of disputes. Not all fields are available
    in all events, and the presence of these fields is dependent on the card network
    and the event type. If the field is populated by the network, we will pass it
    through as is unless otherwise specified. Please consult the official network
    documentation for more details about these fields and how to use them.
    """

    result: Literal[
        "ACCOUNT_PAUSED",
        "ACCOUNT_STATE_REVIEW",
        "ACCOUNT_STATE_TRANSACTION_FAIL",
        "APPROVED",
        "BANK_CONNECTION_ERROR",
        "BANK_NOT_VERIFIED",
        "CARD_CLOSED",
        "CARD_PAUSED",
        "DECLINED",
        "DO_NOT_HONOR_ADVICE",
        "FRAUD_ADVICE",
        "IGNORED_TTL_EXPIRY",
        "SUSPECTED_FRAUD",
        "INACTIVE_ACCOUNT",
        "INCORRECT_PIN",
        "INVALID_CARD_DETAILS",
        "INSUFFICIENT_FUNDS",
        "INSUFFICIENT_FUNDS_PRELOAD",
        "INVALID_TRANSACTION",
        "MERCHANT_BLACKLIST",
        "MERCHANT_INVALID_ADVICE",
        "ORIGINAL_NOT_FOUND",
        "PREVIOUSLY_COMPLETED",
        "SINGLE_USE_RECHARGED",
        "SWITCH_INOPERATIVE_ADVICE",
        "UNAUTHORIZED_MERCHANT",
        "UNKNOWN_CARDUSER",
        "UNKNOWN_HOST_TIMEOUT",
        "USER_TRANSACTION_LIMIT",
    ]

    rule_results: List[EventRuleResult]

    type: Literal[
        "AUTHORIZATION",
        "AUTHORIZATION_ADVICE",
        "AUTHORIZATION_EXPIRY",
        "AUTHORIZATION_REVERSAL",
        "BALANCE_INQUIRY",
        "CLEARING",
        "CORRECTION_CREDIT",
        "CORRECTION_DEBIT",
        "CREDIT_AUTHORIZATION",
        "CREDIT_AUTHORIZATION_ADVICE",
        "FINANCIAL_AUTHORIZATION",
        "FINANCIAL_CREDIT_AUTHORIZATION",
        "RETURN",
        "RETURN_REVERSAL",
    ]
    """Type of transaction event"""

    account_type: Optional[Literal["CHECKING", "SAVINGS"]] = None

    network_specific_data: Optional[EventNetworkSpecificData] = None


class Transaction(BaseModel):
    token: str
    """Globally unique identifier."""

    account_token: str
    """The token for the account associated with this transaction."""

    acquirer_fee: Optional[int] = None
    """
    Fee assessed by the merchant and paid for by the cardholder in the smallest unit
    of the currency. Will be zero if no fee is assessed. Rebates may be transmitted
    as a negative value to indicate credited fees.
    """

    acquirer_reference_number: Optional[str] = None
    """
    Unique identifier assigned to a transaction by the acquirer that can be used in
    dispute and chargeback filing. This field has been deprecated in favor of the
    `acquirer_reference_number` that resides in the event-level `network_info`.
    """

    amount: int
    """
    When the transaction is pending, this represents the authorization amount of the
    transaction in the anticipated settlement currency. Once the transaction has
    settled, this field represents the settled amount in the settlement currency.
    """

    amounts: Amounts

    authorization_amount: Optional[int] = None
    """
    The authorization amount of the transaction in the anticipated settlement
    currency.
    """

    authorization_code: Optional[str] = None
    """
    A fixed-width 6-digit numeric identifier that can be used to identify a
    transaction with networks.
    """

    avs: Optional[Avs] = None

    card_token: str
    """Token for the card used in this transaction."""

    cardholder_authentication: Optional[CardholderAuthentication] = None

    created: datetime
    """Date and time when the transaction first occurred. UTC time zone."""

    financial_account_token: Optional[str] = None

    merchant: Merchant
    """Merchant information including full location details."""

    merchant_amount: Optional[int] = None
    """Analogous to the 'amount', but in the merchant currency."""

    merchant_authorization_amount: Optional[int] = None
    """Analogous to the 'authorization_amount', but in the merchant currency."""

    merchant_currency: str
    """3-character alphabetic ISO 4217 code for the local currency of the transaction."""

    network: Optional[
        Literal["ALLPOINT", "AMEX", "INTERLINK", "MAESTRO", "MASTERCARD", "MONEYPASS", "NYCE", "UNKNOWN", "VISA"]
    ] = None
    """Card network of the authorization.

    Value is `UNKNOWN` when Lithic cannot determine the network code from the
    upstream provider.
    """

    network_risk_score: Optional[int] = None
    """
    Network-provided score assessing risk level associated with a given
    authorization. Scores are on a range of 0-999, with 0 representing the lowest
    risk and 999 representing the highest risk. For Visa transactions, where the raw
    score has a range of 0-99, Lithic will normalize the score by multiplying the
    raw score by 10x.
    """

    pos: Optional[Pos] = None
    """Point of sale data for the transaction.

    Null when no point of sale data is available, such as clearing-only records that
    never went through authorization
    """

    result: Literal[
        "ACCOUNT_PAUSED",
        "ACCOUNT_STATE_REVIEW",
        "ACCOUNT_STATE_TRANSACTION_FAIL",
        "APPROVED",
        "BANK_CONNECTION_ERROR",
        "BANK_NOT_VERIFIED",
        "CARD_CLOSED",
        "CARD_PAUSED",
        "DECLINED",
        "DO_NOT_HONOR_ADVICE",
        "FRAUD_ADVICE",
        "IGNORED_TTL_EXPIRY",
        "SUSPECTED_FRAUD",
        "INACTIVE_ACCOUNT",
        "INCORRECT_PIN",
        "INVALID_CARD_DETAILS",
        "INSUFFICIENT_FUNDS",
        "INSUFFICIENT_FUNDS_PRELOAD",
        "INVALID_TRANSACTION",
        "MERCHANT_BLACKLIST",
        "MERCHANT_INVALID_ADVICE",
        "ORIGINAL_NOT_FOUND",
        "PREVIOUSLY_COMPLETED",
        "SINGLE_USE_RECHARGED",
        "SWITCH_INOPERATIVE_ADVICE",
        "UNAUTHORIZED_MERCHANT",
        "UNKNOWN_CARDUSER",
        "UNKNOWN_HOST_TIMEOUT",
        "USER_TRANSACTION_LIMIT",
    ]

    service_location: Optional[ServiceLocation] = None
    """
    Where the cardholder received the service, when different from the card acceptor
    location. This is populated from network data elements such as Mastercard DE-122
    SE1 SF9-14 and Visa F34 DS02.
    """

    settled_amount: int
    """The settled amount of the transaction in the settlement currency."""

    status: Literal["DECLINED", "EXPIRED", "PENDING", "SETTLED", "VOIDED"]
    """Status of the transaction."""

    tags: Dict[str, str]
    """Key-value pairs for tagging resources.

    Tags allow you to associate arbitrary metadata with a resource for your own
    purposes. A resource can have at most 50 tags, with keys up to 40 characters and
    values up to 500 characters
    """

    token_info: Optional[TokenInfo] = None

    updated: datetime
    """Date and time when the transaction last updated. UTC time zone."""

    events: Optional[List[Event]] = None
