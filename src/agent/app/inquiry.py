"""Strict, deterministic tool adapter for the first banking inquiry capability.

This module has no HTTP routes, model access, or database access. The caller
must supply trusted context independently of the tool arguments. The backend
is responsible for authenticating that context and enforcing authorization,
resource ownership, consent, expiry, revocation, and audit requirements.
"""

from __future__ import annotations

import re
from datetime import datetime
from typing import Literal, Protocol, TypeVar, cast

Operation = Literal["balance", "movements"]
ContextT = TypeVar("ContextT")
ContextContraT = TypeVar("ContextContraT", contravariant=True)

MAX_MOVEMENTS = 100
_IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}", re.ASCII)
_BALANCE = re.compile(r"(?:0|[1-9][0-9]{0,17})\.[0-9]{2}", re.ASCII)
_MOVEMENT_AMOUNT = re.compile(r"-?(?:0|[1-9][0-9]{0,17})\.[0-9]{2}", re.ASCII)
_UTC_TIMESTAMP = re.compile(
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
    r"(?:\.[0-9]{1,9})?(?:Z|\+00:00)",
    re.ASCII,
)


class ToolRequestError(ValueError):
    """The untrusted tool arguments are not an allowed inquiry."""


class InquiryUnavailable(RuntimeError):
    """An inquiry was denied, failed, or returned an invalid response."""


class InquiryBackend(Protocol[ContextContraT]):
    """An authorized service boundary, independent of the tool/model.

    Return an authorized response in the agreed contract shape, or raise.
    The backend must not infer identity or authorization from an account ID.
    """

    def inquiry(
        self, context: ContextContraT, operation: Operation, account_id: str
    ) -> object: ...


def _exact_object(value: object, keys: set[str]) -> bool:
    return type(value) is dict and set(value) == keys


def _identifier(value: object) -> bool:
    return type(value) is str and _IDENTIFIER.fullmatch(value) is not None


def _money(value: object, *, signed: bool) -> bool:
    if type(value) is not str:
        return False
    pattern = _MOVEMENT_AMOUNT if signed else _BALANCE
    return pattern.fullmatch(value) is not None and value != "-0.00"


def _timestamp(value: object) -> bool:
    if type(value) is not str or _UTC_TIMESTAMP.fullmatch(value) is None:
        return False
    # Reject invalid dates and times even when they match the lexical form.
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return True


def _validated_response(
    value: object, operation: Operation, account_id: str
) -> dict[str, object]:
    keys = {"account_id", "currency"}
    keys.add("available_balance" if operation == "balance" else "movements")
    if not _exact_object(value, keys):
        raise InquiryUnavailable("Inquiry unavailable")
    response = cast(dict[str, object], value)
    if (
        not _identifier(response["account_id"])
        or response["account_id"] != account_id
        or type(response["currency"]) is not str
        or response["currency"] != "ARS"
    ):
        raise InquiryUnavailable("Inquiry unavailable")

    if operation == "balance":
        amount = response["available_balance"]
        if not _money(amount, signed=False):
            raise InquiryUnavailable("Inquiry unavailable")
        return {
            "account_id": account_id,
            "currency": "ARS",
            "available_balance": amount,
        }

    rows = response["movements"]
    if type(rows) is not list or len(rows) > MAX_MOVEMENTS:
        raise InquiryUnavailable("Inquiry unavailable")
    validated: list[dict[str, object]] = []
    seen_ids: set[str] = set()
    for value in rows:
        if not _exact_object(value, {"movement_id", "booked_at", "amount"}):
            raise InquiryUnavailable("Inquiry unavailable")
        row = cast(dict[str, object], value)
        if (
            not _identifier(row["movement_id"])
            or not _timestamp(row["booked_at"])
            or not _money(row["amount"], signed=True)
        ):
            raise InquiryUnavailable("Inquiry unavailable")
        movement_id = cast(str, row["movement_id"])
        if movement_id in seen_ids:
            raise InquiryUnavailable("Inquiry unavailable")
        seen_ids.add(movement_id)
        validated.append(
            {
                "movement_id": movement_id,
                "booked_at": row["booked_at"],
                "amount": row["amount"],
            }
        )
    return {"account_id": account_id, "currency": "ARS", "movements": validated}


def execute_inquiry(
    arguments: object,
    *,
    trusted_context: ContextT,
    backend: InquiryBackend[ContextT],
) -> dict[str, object]:
    """Validate the allowlisted request and return only authorized contract data.

    Authorization remains the backend's responsibility. Context must come
    from the trusted caller, not from model output or untrusted user input.
    No fallback balances, amounts, currencies, or movements are synthesized.
    """
    if not _exact_object(arguments, {"operation", "account_id"}):
        raise ToolRequestError("Invalid inquiry arguments")
    request = cast(dict[str, object], arguments)
    operation = request["operation"]
    account_id = request["account_id"]
    if (
        type(operation) is not str
        or operation not in ("balance", "movements")
        or not _identifier(account_id)
    ):
        raise ToolRequestError("Invalid inquiry arguments")
    if trusted_context is None:
        raise InquiryUnavailable("Inquiry unavailable")

    allowed_operation = cast(Operation, operation)
    requested_account = cast(str, account_id)
    try:
        value = backend.inquiry(trusted_context, allowed_operation, requested_account)
    except Exception:
        # The caller must not receive backend exceptions, secrets, or account
        # existence information. A trusted backend records the audit outcome.
        raise InquiryUnavailable("Inquiry unavailable") from None
    return _validated_response(value, allowed_operation, requested_account)
