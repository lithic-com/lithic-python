# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from ..._models import BaseModel

__all__ = [
    "V2ListResultsResponse",
    "AuthorizationResult",
    "AuthorizationResultAction",
    "AuthorizationResultActionDeclineActionAuthorization",
    "AuthorizationResultActionChallengeActionAuthorization",
    "AsaFallbackAuthorizationResult",
    "AsaFallbackAuthorizationResultAction",
    "AsaFallbackAuthorizationResultActionDeclineActionAuthorization",
    "AsaFallbackAuthorizationResultActionChallengeActionAuthorization",
    "AsaFallbackAuthorizationResultActionApproveActionAsaFallbackAuthorization",
    "AsaFallbackAuthorizationResultActionPartialApproveActionAsaFallbackAuthorization",
    "Authentication3DSResult",
    "Authentication3DsResultAction",
    "TokenizationResult",
    "TokenizationResultAction",
    "TokenizationResultActionDeclineActionTokenization",
    "TokenizationResultActionRequireTfaAction",
    "ACHResult",
    "ACHResultAction",
    "ACHResultActionApproveActionACH",
    "ACHResultActionReturnAction",
    "CardTransactionUpdateResult",
    "CardTransactionUpdateResultAction",
    "CardTransactionUpdateResultActionTagAction",
    "CardTransactionUpdateResultActionCreateCaseAction",
    "ACHPaymentUpdateResult",
    "ACHPaymentUpdateResultAction",
    "ACHPaymentUpdateResultActionTagAction",
    "ACHPaymentUpdateResultActionCreateCaseAction",
]


class AuthorizationResultActionDeclineActionAuthorization(BaseModel):
    code: Literal[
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
    """The detailed result code explaining the specific reason for the decline"""

    type: Literal["DECLINE"]

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


class AuthorizationResultActionChallengeActionAuthorization(BaseModel):
    type: Literal["CHALLENGE"]

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


AuthorizationResultAction: TypeAlias = Union[
    AuthorizationResultActionDeclineActionAuthorization, AuthorizationResultActionChallengeActionAuthorization
]


class AuthorizationResult(BaseModel):
    token: str
    """Globally unique identifier for the evaluation"""

    actions: List[AuthorizationResultAction]
    """Actions returned by the rule evaluation"""

    auth_rule_token: str
    """The Auth Rule token"""

    evaluation_time: datetime
    """Timestamp of the rule evaluation"""

    event_stream: Literal["AUTHORIZATION"]
    """The event stream during which the rule was evaluated"""

    event_token: str
    """Token of the event that triggered the evaluation"""

    mode: Literal["ACTIVE", "INACTIVE"]
    """The state of the Auth Rule"""

    rule_version: int
    """Version of the rule that was evaluated"""

    transaction_token: Optional[str] = None
    """The token of the transaction that triggered the rule evaluation"""


class AsaFallbackAuthorizationResultActionDeclineActionAuthorization(BaseModel):
    code: Literal[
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
    """The detailed result code explaining the specific reason for the decline"""

    type: Literal["DECLINE"]


class AsaFallbackAuthorizationResultActionChallengeActionAuthorization(BaseModel):
    type: Literal["CHALLENGE"]


class AsaFallbackAuthorizationResultActionApproveActionAsaFallbackAuthorization(BaseModel):
    """
    An applicable fallback rule approves the authorization unless it declines, challenges, or partially approves it, so this action does not change the outcome. It records the rule's explanation in the rule results.
    """

    type: Literal["APPROVE"]

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


class AsaFallbackAuthorizationResultActionPartialApproveActionAsaFallbackAuthorization(BaseModel):
    approved_amount: int
    """The amount approved, in the smallest unit of the cardholder billing currency"""

    type: Literal["PARTIAL_APPROVE"]

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


AsaFallbackAuthorizationResultAction: TypeAlias = Union[
    AsaFallbackAuthorizationResultActionDeclineActionAuthorization,
    AsaFallbackAuthorizationResultActionChallengeActionAuthorization,
    AsaFallbackAuthorizationResultActionApproveActionAsaFallbackAuthorization,
    AsaFallbackAuthorizationResultActionPartialApproveActionAsaFallbackAuthorization,
]


class AsaFallbackAuthorizationResult(BaseModel):
    token: str
    """Globally unique identifier for the evaluation"""

    actions: List[AsaFallbackAuthorizationResultAction]
    """Actions returned by the rule evaluation"""

    auth_rule_token: str
    """The Auth Rule token"""

    evaluation_time: datetime
    """Timestamp of the rule evaluation"""

    event_stream: Literal["ASA_FALLBACK_AUTHORIZATION"]
    """The event stream during which the rule was evaluated"""

    event_token: str
    """Token of the event that triggered the evaluation"""

    mode: Literal["ACTIVE", "INACTIVE"]
    """The state of the Auth Rule"""

    rule_version: int
    """Version of the rule that was evaluated"""

    transaction_token: Optional[str] = None
    """The token of the transaction that triggered the rule evaluation"""


class Authentication3DsResultAction(BaseModel):
    type: Literal["DECLINE", "CHALLENGE"]

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


class Authentication3DSResult(BaseModel):
    token: str
    """Globally unique identifier for the evaluation"""

    actions: List[Authentication3DsResultAction]
    """Actions returned by the rule evaluation"""

    auth_rule_token: str
    """The Auth Rule token"""

    evaluation_time: datetime
    """Timestamp of the rule evaluation"""

    event_stream: Literal["THREE_DS_AUTHENTICATION"]
    """The event stream during which the rule was evaluated"""

    event_token: str
    """Token of the event that triggered the evaluation"""

    mode: Literal["ACTIVE", "INACTIVE"]
    """The state of the Auth Rule"""

    rule_version: int
    """Version of the rule that was evaluated"""

    transaction_token: Optional[str] = None
    """The token of the transaction that triggered the rule evaluation"""


class TokenizationResultActionDeclineActionTokenization(BaseModel):
    type: Literal["DECLINE"]
    """Decline the tokenization request"""

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""

    reason: Optional[
        Literal[
            "ACCOUNT_SCORE_1",
            "DEVICE_SCORE_1",
            "ALL_WALLET_DECLINE_REASONS_PRESENT",
            "WALLET_RECOMMENDED_DECISION_RED",
            "CVC_MISMATCH",
            "CARD_EXPIRY_MONTH_MISMATCH",
            "CARD_EXPIRY_YEAR_MISMATCH",
            "CARD_INVALID_STATE",
            "CUSTOMER_RED_PATH",
            "INVALID_CUSTOMER_RESPONSE",
            "NETWORK_FAILURE",
            "GENERIC_DECLINE",
            "DIGITAL_CARD_ART_REQUIRED",
        ]
    ] = None
    """Reason code for declining the tokenization request"""


class TokenizationResultActionRequireTfaAction(BaseModel):
    type: Literal["REQUIRE_TFA"]
    """Require two-factor authentication for the tokenization request"""

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""

    reason: Optional[
        Literal[
            "WALLET_RECOMMENDED_TFA",
            "SUSPICIOUS_ACTIVITY",
            "DEVICE_RECENTLY_LOST",
            "TOO_MANY_RECENT_ATTEMPTS",
            "TOO_MANY_RECENT_TOKENS",
            "TOO_MANY_DIFFERENT_CARDHOLDERS",
            "OUTSIDE_HOME_TERRITORY",
            "HAS_SUSPENDED_TOKENS",
            "HIGH_RISK",
            "ACCOUNT_SCORE_LOW",
            "DEVICE_SCORE_LOW",
            "CARD_STATE_TFA",
            "HARDCODED_TFA",
            "CUSTOMER_RULE_TFA",
            "DEVICE_HOST_CARD_EMULATION",
        ]
    ] = None
    """Reason code for requiring two-factor authentication"""


TokenizationResultAction: TypeAlias = Union[
    TokenizationResultActionDeclineActionTokenization, TokenizationResultActionRequireTfaAction
]


class TokenizationResult(BaseModel):
    token: str
    """Globally unique identifier for the evaluation"""

    actions: List[TokenizationResultAction]
    """Actions returned by the rule evaluation"""

    auth_rule_token: str
    """The Auth Rule token"""

    evaluation_time: datetime
    """Timestamp of the rule evaluation"""

    event_stream: Literal["TOKENIZATION"]
    """The event stream during which the rule was evaluated"""

    event_token: str
    """Token of the event that triggered the evaluation"""

    mode: Literal["ACTIVE", "INACTIVE"]
    """The state of the Auth Rule"""

    rule_version: int
    """Version of the rule that was evaluated"""

    transaction_token: Optional[str] = None
    """The token of the transaction that triggered the rule evaluation"""


class ACHResultActionApproveActionACH(BaseModel):
    type: Literal["APPROVE"]
    """Approve the ACH transaction"""

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


class ACHResultActionReturnAction(BaseModel):
    code: Literal[
        "R01",
        "R02",
        "R03",
        "R04",
        "R05",
        "R06",
        "R07",
        "R08",
        "R09",
        "R10",
        "R11",
        "R12",
        "R13",
        "R14",
        "R15",
        "R16",
        "R17",
        "R18",
        "R19",
        "R20",
        "R21",
        "R22",
        "R23",
        "R24",
        "R25",
        "R26",
        "R27",
        "R28",
        "R29",
        "R30",
        "R31",
        "R32",
        "R33",
        "R34",
        "R35",
        "R36",
        "R37",
        "R38",
        "R39",
        "R40",
        "R41",
        "R42",
        "R43",
        "R44",
        "R45",
        "R46",
        "R47",
        "R50",
        "R51",
        "R52",
        "R53",
        "R61",
        "R62",
        "R67",
        "R68",
        "R69",
        "R70",
        "R71",
        "R72",
        "R73",
        "R74",
        "R75",
        "R76",
        "R77",
        "R80",
        "R81",
        "R82",
        "R83",
        "R84",
        "R85",
    ]
    """NACHA return code to use when returning the transaction.

    Note that the list of available return codes is subject to an allowlist
    configured at the program level
    """

    type: Literal["RETURN"]
    """Return the ACH transaction"""

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


ACHResultAction: TypeAlias = Union[ACHResultActionApproveActionACH, ACHResultActionReturnAction]


class ACHResult(BaseModel):
    token: str
    """Globally unique identifier for the evaluation"""

    actions: List[ACHResultAction]
    """Actions returned by the rule evaluation"""

    auth_rule_token: str
    """The Auth Rule token"""

    evaluation_time: datetime
    """Timestamp of the rule evaluation"""

    event_stream: Literal["ACH_CREDIT_RECEIPT", "ACH_DEBIT_RECEIPT"]
    """The event stream during which the rule was evaluated"""

    event_token: str
    """Token of the event that triggered the evaluation"""

    mode: Literal["ACTIVE", "INACTIVE"]
    """The state of the Auth Rule"""

    rule_version: int
    """Version of the rule that was evaluated"""

    transaction_token: Optional[str] = None
    """The token of the transaction that triggered the rule evaluation"""


class CardTransactionUpdateResultActionTagAction(BaseModel):
    key: str
    """The key of the tag to apply to the transaction"""

    type: Literal["TAG"]
    """Tag the transaction with key-value metadata"""

    value: str
    """The value of the tag to apply to the transaction"""

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


class CardTransactionUpdateResultActionCreateCaseAction(BaseModel):
    queue_token: str
    """The token of the queue to create the case in"""

    scope: Literal["CARD", "ACCOUNT", "PROGRAM"]
    """The scope of the case to create"""

    type: Literal["CREATE_CASE"]
    """Create a case for the transaction"""

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


CardTransactionUpdateResultAction: TypeAlias = Union[
    CardTransactionUpdateResultActionTagAction, CardTransactionUpdateResultActionCreateCaseAction
]


class CardTransactionUpdateResult(BaseModel):
    token: str
    """Globally unique identifier for the evaluation"""

    actions: List[CardTransactionUpdateResultAction]
    """Actions returned by the rule evaluation"""

    auth_rule_token: str
    """The Auth Rule token"""

    evaluation_time: datetime
    """Timestamp of the rule evaluation"""

    event_stream: Literal["CARD_TRANSACTION_UPDATE"]
    """The event stream during which the rule was evaluated"""

    event_token: str
    """Token of the event that triggered the evaluation"""

    mode: Literal["ACTIVE", "INACTIVE"]
    """The state of the Auth Rule"""

    rule_version: int
    """Version of the rule that was evaluated"""

    transaction_token: Optional[str] = None
    """The token of the transaction that triggered the rule evaluation"""


class ACHPaymentUpdateResultActionTagAction(BaseModel):
    key: str
    """The key of the tag to apply to the payment"""

    type: Literal["TAG"]
    """Tag the payment with key-value metadata"""

    value: str
    """The value of the tag to apply to the payment"""

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


class ACHPaymentUpdateResultActionCreateCaseAction(BaseModel):
    queue_token: str
    """The token of the queue to create the case in"""

    scope: Literal["FINANCIAL_ACCOUNT", "PROGRAM"]
    """The scope of the case to create"""

    type: Literal["CREATE_CASE"]
    """Create a case for the payment"""

    explanation: Optional[str] = None
    """Optional explanation for why this action was taken"""


ACHPaymentUpdateResultAction: TypeAlias = Union[
    ACHPaymentUpdateResultActionTagAction, ACHPaymentUpdateResultActionCreateCaseAction
]


class ACHPaymentUpdateResult(BaseModel):
    token: str
    """Globally unique identifier for the evaluation"""

    actions: List[ACHPaymentUpdateResultAction]
    """Actions returned by the rule evaluation"""

    auth_rule_token: str
    """The Auth Rule token"""

    evaluation_time: datetime
    """Timestamp of the rule evaluation"""

    event_stream: Literal["ACH_PAYMENT_UPDATE"]
    """The event stream during which the rule was evaluated"""

    event_token: str
    """Token of the event that triggered the evaluation"""

    mode: Literal["ACTIVE", "INACTIVE"]
    """The state of the Auth Rule"""

    rule_version: int
    """Version of the rule that was evaluated"""

    transaction_token: Optional[str] = None
    """The token of the transaction that triggered the rule evaluation"""


V2ListResultsResponse: TypeAlias = Union[
    AuthorizationResult,
    AsaFallbackAuthorizationResult,
    Authentication3DSResult,
    TokenizationResult,
    ACHResult,
    CardTransactionUpdateResult,
    ACHPaymentUpdateResult,
]
