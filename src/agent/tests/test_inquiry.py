"""Offline contract tests, using a mocked authorization/service boundary."""

from __future__ import annotations

import unittest
from unittest.mock import Mock

from app.inquiry import (
    MAX_MOVEMENTS,
    InquiryUnavailable,
    ToolRequestError,
    execute_inquiry,
)


class InquiryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.backend = Mock()
        self.context = object()
        self.balance_request = {"operation": "balance", "account_id": "account-001"}
        self.balance = {
            "account_id": "account-001",
            "currency": "ARS",
            "available_balance": "850000.00",
        }
        self.movements_request = {
            "operation": "movements",
            "account_id": "account-001",
        }
        self.row = {
            "movement_id": "movement-001",
            "booked_at": "2026-12-30T12:00:00Z",
            "amount": "-350.50",
        }
        self.movements = {
            "account_id": "account-001",
            "currency": "ARS",
            "movements": [self.row],
        }

    def call(self, request: object) -> dict[str, object]:
        return execute_inquiry(
            request, trusted_context=self.context, backend=self.backend
        )

    def test_balance_preserves_exact_amount_and_trusted_context(self) -> None:
        self.backend.inquiry.return_value = self.balance
        result = self.call(self.balance_request)
        self.assertEqual(result, self.balance)
        self.assertIsNot(result, self.balance)
        self.backend.inquiry.assert_called_once_with(
            self.context, "balance", "account-001"
        )

    def test_movement_preserves_signed_amount_and_timestamp(self) -> None:
        self.backend.inquiry.return_value = self.movements
        result = self.call(self.movements_request)
        self.assertEqual(result, self.movements)
        self.assertIsNot(result["movements"], self.movements["movements"])
        self.backend.inquiry.assert_called_once_with(
            self.context, "movements", "account-001"
        )

    def test_empty_movements(self) -> None:
        self.backend.inquiry.return_value = {**self.movements, "movements": []}
        self.assertEqual(self.call(self.movements_request)["movements"], [])

    def test_untrusted_identity_scope_or_extra_arguments_never_reach_backend(self) -> None:
        for key in ("customer_id", "user_id", "scope", "token", "trusted_context"):
            with self.subTest(key=key):
                with self.assertRaises(ToolRequestError):
                    self.call({**self.balance_request, key: "attacker-controlled"})
        self.backend.inquiry.assert_not_called()

    def test_reject_unsupported_operation_and_invalid_request(self) -> None:
        for request in (
            None,
            {},
            ["balance", "account-001"],
            {"operation": "transfer", "account_id": "account-001"},
            {"operation": "balance", "account_id": " "},
            {"operation": "balance", "account_id": "../account-001"},
            {"operation": "balance", "account_id": 123},
            {"operation": True, "account_id": "account-001"},
            {"operation": "balance", "account_id": "x" * 129},
        ):
            with self.subTest(request=request):
                with self.assertRaises(ToolRequestError):
                    self.call(request)
        self.backend.inquiry.assert_not_called()

    def test_missing_trusted_context_fails_closed(self) -> None:
        with self.assertRaises(InquiryUnavailable):
            execute_inquiry(
                self.balance_request, trusted_context=None, backend=self.backend
            )
        self.backend.inquiry.assert_not_called()

    def test_backend_denial_and_errors_do_not_leak_details(self) -> None:
        for error in (
            PermissionError("private denial"),
            TimeoutError("private timeout"),
            RuntimeError("private failure"),
        ):
            with self.subTest(error=type(error).__name__):
                self.backend.inquiry.side_effect = error
                with self.assertRaisesRegex(InquiryUnavailable, "^Inquiry unavailable$"):
                    self.call(self.balance_request)

    def test_reject_denial_and_unknown_backend_response_shapes(self) -> None:
        for response in (
            None,
            False,
            {"error": "denied"},
            {**self.balance, "extra": "not allowed"},
            {"account_id": "account-001", "currency": "ARS"},
            self.movements,
            {**self.balance, "currency": "USD"},
        ):
            with self.subTest(response=response):
                self.backend.inquiry.return_value = response
                with self.assertRaises(InquiryUnavailable):
                    self.call(self.balance_request)

    def test_cross_account_responses_fail_closed(self) -> None:
        for request, response in (
            (self.balance_request, self.balance),
            (self.movements_request, self.movements),
        ):
            with self.subTest(operation=request["operation"]):
                self.backend.inquiry.return_value = {
                    **response,
                    "account_id": "account-002",
                }
                with self.assertRaises(InquiryUnavailable):
                    self.call(request)

    def test_balance_requires_exact_canonical_decimal_string(self) -> None:
        for amount in (
            850000.00,
            850000,
            None,
            True,
            "850000",
            "850000.0",
            "850000.000",
            "0850000.00",
            "8.5e5",
            "NaN",
            "850000.00\n",
            "١.٠٠",
            "-1.00",
            "-0.00",
            "1" * 19 + ".00",
        ):
            with self.subTest(amount=amount):
                self.backend.inquiry.return_value = {
                    **self.balance,
                    "available_balance": amount,
                }
                with self.assertRaises(InquiryUnavailable):
                    self.call(self.balance_request)

    def test_movement_malformed_row_rejected(self) -> None:
        for row in (
            {},
            {**self.row, "account_id": "account-002"},
            {**self.row, "amount": -350.50},
            {**self.row, "amount": "-0.00"},
            {**self.row, "booked_at": "2026-02-30T12:00:00Z"},
            {**self.row, "booked_at": "2026-12-30T12:00:00+03:00"},
            {**self.row, "booked_at": "2026-12-30T12:00:00"},
            {**self.row, "movement_id": ""},
        ):
            with self.subTest(row=row):
                self.backend.inquiry.return_value = {**self.movements, "movements": [row]}
                with self.assertRaises(InquiryUnavailable):
                    self.call(self.movements_request)

    def test_movements_are_bounded_and_unique(self) -> None:
        full = [
            {**self.row, "movement_id": f"movement-{i:03d}"}
            for i in range(MAX_MOVEMENTS)
        ]
        self.backend.inquiry.return_value = {**self.movements, "movements": full}
        self.assertEqual(len(self.call(self.movements_request)["movements"]), MAX_MOVEMENTS)
        for rows in (
            [*full, {**self.row, "movement_id": "movement-extra"}],
            [self.row, self.row],
            (self.row,),
        ):
            with self.subTest(length=len(rows)):
                self.backend.inquiry.return_value = {**self.movements, "movements": rows}
                with self.assertRaises(InquiryUnavailable):
                    self.call(self.movements_request)


if __name__ == "__main__":
    unittest.main()
