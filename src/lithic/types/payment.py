# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import date, datetime
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel
from .wire_party_details import WirePartyDetails

__all__ = [
    "Payment",
    "Event",
    "MethodAttributes",
    "MethodAttributesACHMethodAttributes",
    "MethodAttributesWireMethodAttributes",
    "MethodAttributesStablecoinMethodAttributes",
    "RelatedAccountTokens",
]


class Event(BaseModel):
    """
    Note: Inbound wire transfers are coming soon (availability varies by partner bank). Wire-related fields below are a preview. To learn more, contact your customer success manager.

    Payment Event
    """

    token: str
    """Globally unique identifier."""

    amount: int
    """
    Amount of the financial event that has been settled in the currency's smallest
    unit (e.g., cents).
    """

    created: datetime
    """Date and time when the financial event occurred. UTC time zone."""

    result: Literal["APPROVED", "DECLINED"]
    """
    APPROVED financial events were successful while DECLINED financial events were
    declined by user, Lithic, or the network.
    """

    type: Literal[
        "ACH_ORIGINATION_CANCELLED",
        "ACH_ORIGINATION_INITIATED",
        "ACH_ORIGINATION_PROCESSED",
        "ACH_ORIGINATION_REJECTED",
        "ACH_ORIGINATION_RELEASED",
        "ACH_ORIGINATION_REVIEWED",
        "ACH_ORIGINATION_SETTLED",
        "ACH_ORIGINATION_SUBMITTED",
        "ACH_RECEIPT_PROCESSED",
        "ACH_RECEIPT_RELEASED",
        "ACH_RECEIPT_RELEASED_EARLY",
        "ACH_RECEIPT_SETTLED",
        "ACH_RETURN_INITIATED",
        "ACH_RETURN_PROCESSED",
        "ACH_RETURN_REJECTED",
        "ACH_RETURN_SETTLED",
        "WIRE_TRANSFER_INBOUND_RECEIVED",
        "WIRE_TRANSFER_INBOUND_SETTLED",
        "WIRE_TRANSFER_INBOUND_BLOCKED",
        "WIRE_RETURN_OUTBOUND_INITIATED",
        "WIRE_RETURN_OUTBOUND_SENT",
        "WIRE_RETURN_OUTBOUND_SETTLED",
        "WIRE_RETURN_OUTBOUND_REJECTED",
        "STABLECOIN_RECEIVED",
        "STABLECOIN_INITIATED",
        "STABLECOIN_REVIEWED",
        "STABLECOIN_SENT",
        "STABLECOIN_SETTLED",
        "STABLECOIN_REJECTED",
    ]
    """
    Note: Inbound wire transfers are coming soon (availability varies by partner
    bank). Wire-related event types below are a preview. To learn more, contact your
    customer success manager.

    Event types:

    ACH events:

    - `ACH_ORIGINATION_INITIATED` - ACH origination received and pending
      approval/release from an ACH hold.
    - `ACH_ORIGINATION_REVIEWED` - ACH origination has completed the review process.
    - `ACH_ORIGINATION_SUBMITTED` - ACH origination file has been submitted and is
      awaiting acknowledgement from the Federal Reserve.
    - `ACH_ORIGINATION_CANCELLED` - ACH origination has been cancelled.
    - `ACH_ORIGINATION_PROCESSED` - ACH origination has been processed and sent to
      the Federal Reserve.
    - `ACH_ORIGINATION_SETTLED` - ACH origination has settled.
    - `ACH_ORIGINATION_RELEASED` - ACH origination released from pending to
      available balance.
    - `ACH_ORIGINATION_REJECTED` - ACH origination was rejected and will not settle.
    - `ACH_RECEIPT_PROCESSED` - ACH receipt pending release from an ACH holder.
    - `ACH_RECEIPT_SETTLED` - ACH receipt funds have settled.
    - `ACH_RECEIPT_RELEASED` - ACH receipt released from pending to available
      balance.
    - `ACH_RECEIPT_RELEASED_EARLY` - ACH receipt released early from pending to
      available balance.
    - `ACH_RETURN_INITIATED` - ACH initiated return for an ACH receipt.
    - `ACH_RETURN_PROCESSED` - ACH receipt returned by the Receiving Depository
      Financial Institution.
    - `ACH_RETURN_SETTLED` - ACH return settled by the Receiving Depository
      Financial Institution.
    - `ACH_RETURN_REJECTED` - ACH return was rejected by the Receiving Depository
      Financial Institution.

    Wire transfer events:

    - `WIRE_TRANSFER_INBOUND_RECEIVED` - Inbound wire transfer received from the
      Federal Reserve and pending release to available balance.
    - `WIRE_TRANSFER_INBOUND_SETTLED` - Inbound wire transfer funds released from
      pending to available balance.
    - `WIRE_TRANSFER_INBOUND_BLOCKED` - Inbound wire transfer blocked and funds
      frozen for regulatory review.

    Wire return events:

    - `WIRE_RETURN_OUTBOUND_INITIATED` - Outbound wire return initiated to return
      funds from an inbound wire transfer.
    - `WIRE_RETURN_OUTBOUND_SENT` - Outbound wire return sent to the Federal Reserve
      and pending acceptance.
    - `WIRE_RETURN_OUTBOUND_SETTLED` - Outbound wire return accepted by the Federal
      Reserve and funds returned to sender.
    - `WIRE_RETURN_OUTBOUND_REJECTED` - Outbound wire return rejected by the Federal
      Reserve.

    Stablecoin events:

    - `STABLECOIN_RECEIVED` - Stablecoin pay-in received on-chain and pending
      release to available balance.
    - `STABLECOIN_INITIATED` - Stablecoin withdrawal initiated, with the funds
      placed on hold.
    - `STABLECOIN_REVIEWED` - Stablecoin pay-in or withdrawal has completed the
      review process.
    - `STABLECOIN_SENT` - Stablecoin withdrawal accepted for on-chain submission to
      the destination address, and pending confirmation.
    - `STABLECOIN_SETTLED` - Stablecoin pay-in funds released to available balance,
      or stablecoin withdrawal confirmed on-chain.
    - `STABLECOIN_REJECTED` - Stablecoin withdrawal failed and the hold placed at
      initiation has been reversed.
    """

    detailed_results: Optional[
        List[
            Literal[
                "APPROVED",
                "DECLINED",
                "FUNDS_INSUFFICIENT",
                "ACCOUNT_INVALID",
                "PROGRAM_TRANSACTION_LIMIT_EXCEEDED",
                "PROGRAM_DAILY_LIMIT_EXCEEDED",
                "PROGRAM_MONTHLY_LIMIT_EXCEEDED",
            ]
        ]
    ] = None
    """More detailed reasons for the event"""

    external_id: Optional[str] = None
    """Payment event external ID.

    For ACH transactions, this is the ACH trace number. For inbound wire transfers,
    this is the IMAD (Input Message Accountability Data). For stablecoin payments,
    this is the on-chain transaction hash of the transfer; it is present on events
    that reflect on-chain activity and null on internal lifecycle events.
    """


class MethodAttributesACHMethodAttributes(BaseModel):
    sec_code: Literal["CCD", "PPD", "WEB", "TEL", "CIE", "CTX"]
    """SEC code for ACH transaction"""

    ach_hold_period: Optional[int] = None
    """Number of days the ACH transaction is on hold"""

    addenda: Optional[str] = None
    """Addenda information"""

    company_id: Optional[str] = None
    """Company ID for the ACH transaction"""

    override_company_name: Optional[str] = None
    """Value to override the configured company name with.

    Can only be used if allowed to override
    """

    receipt_routing_number: Optional[str] = None
    """Receipt routing number"""

    recipient_name: Optional[str] = None
    """Name of the recipient on ACH receipts. Reflects the originating bank's record"""

    retries: Optional[int] = None
    """Number of retries attempted"""

    return_reason_code: Optional[str] = None
    """Return reason code if the transaction was returned"""

    trace_numbers: Optional[List[str]] = None
    """Trace numbers for the ACH transaction"""


class MethodAttributesWireMethodAttributes(BaseModel):
    wire_message_type: Optional[str] = None
    """Type of wire message"""

    wire_network: Literal["FEDWIRE", "SWIFT"]
    """Type of wire transfer"""

    creditor: Optional[WirePartyDetails] = None

    debtor: Optional[WirePartyDetails] = None

    message_id: Optional[str] = None
    """
    Point to point reference identifier, as assigned by the instructing party, used
    for tracking the message through the Fedwire system
    """

    remittance_information: Optional[str] = None
    """Payment details or invoice reference"""


class MethodAttributesStablecoinMethodAttributes(BaseModel):
    chain: str
    """Blockchain the stablecoin transfer settled on"""

    transaction_hash: Optional[str] = None
    """On-chain transaction hash of the transfer.

    Null until the transfer has settled on chain
    """


MethodAttributes: TypeAlias = Union[
    MethodAttributesACHMethodAttributes,
    MethodAttributesWireMethodAttributes,
    MethodAttributesStablecoinMethodAttributes,
]


class RelatedAccountTokens(BaseModel):
    """Account tokens related to a payment transaction"""

    account_token: Optional[str] = None
    """Globally unique identifier for the account"""

    business_account_token: Optional[str] = None
    """Globally unique identifier for the business account"""


class Payment(BaseModel):
    """Payment transaction"""

    token: str
    """Unique identifier for the transaction"""

    category: Literal[
        "ACH",
        "WIRE",
        "STABLECOIN",
        "INTRA_BANK",
        "BALANCE_OR_FUNDING",
        "FEE",
        "REWARD",
        "ADJUSTMENT",
        "DERECOGNITION",
        "DISPUTE",
        "CARD",
        "EXTERNAL_ACH",
        "EXTERNAL_CHECK",
        "EXTERNAL_FEDNOW",
        "EXTERNAL_RTP",
        "EXTERNAL_STABLECOIN",
        "EXTERNAL_TRANSFER",
        "EXTERNAL_WIRE",
        "MANAGEMENT_ADJUSTMENT",
        "MANAGEMENT_DISPUTE",
        "MANAGEMENT_FEE",
        "MANAGEMENT_REWARD",
        "MANAGEMENT_DISBURSEMENT",
        "HOLD",
        "PROGRAM_FUNDING",
        "PROGRAM_TRANSFER",
    ]
    """Transaction category"""

    created: datetime
    """ISO 8601 timestamp of when the transaction was created"""

    descriptor: str
    """Transaction descriptor"""

    direction: Literal["CREDIT", "DEBIT"]
    """Transfer direction"""

    events: List[Event]
    """List of transaction events"""

    family: Literal["PAYMENT"]
    """PAYMENT - Payment Transaction"""

    financial_account_token: str
    """Financial account token"""

    method: Literal["ACH_NEXT_DAY", "ACH_SAME_DAY", "WIRE", "STABLECOIN"]
    """Transfer method"""

    method_attributes: MethodAttributes
    """Method-specific attributes"""

    pending_amount: int
    """Pending amount in cents"""

    related_account_tokens: Optional[RelatedAccountTokens] = None
    """Account tokens related to a payment transaction"""

    result: Literal["APPROVED", "DECLINED"]
    """Transaction result"""

    settled_amount: int
    """Settled amount in cents"""

    source: Literal["LITHIC", "EXTERNAL", "CUSTOMER"]
    """Transaction source"""

    status: Literal["PENDING", "SETTLED", "DECLINED", "REVERSED", "CANCELED", "RETURNED"]
    """The status of the transaction"""

    updated: datetime
    """ISO 8601 timestamp of when the transaction was last updated"""

    blockchain_recipient_token: Optional[str] = None
    """Token of the blockchain recipient the payout is sent to"""

    currency: Optional[str] = None
    """Currency of the transaction in ISO 4217 format"""

    expected_release_date: Optional[date] = None
    """Expected release date for the transaction"""

    external_bank_account_token: Optional[str] = None
    """External bank account token"""

    tags: Optional[Dict[str, str]] = None
    """Key-value pairs for tagging resources.

    Tags allow you to associate arbitrary metadata with a resource for your own
    purposes. A resource can have at most 50 tags, with keys up to 40 characters and
    values up to 500 characters
    """

    type: Optional[
        Literal[
            "ORIGINATION_CREDIT",
            "ORIGINATION_DEBIT",
            "RECEIPT_CREDIT",
            "RECEIPT_DEBIT",
            "WIRE_INBOUND_PAYMENT",
            "WIRE_INBOUND_ADMIN",
            "WIRE_OUTBOUND_PAYMENT",
            "WIRE_OUTBOUND_ADMIN",
            "WIRE_INBOUND_DRAWDOWN_REQUEST",
            "STABLECOIN_INBOUND",
            "STABLECOIN_OUTBOUND",
        ]
    ] = None

    user_defined_id: Optional[str] = None
    """User-defined identifier"""
