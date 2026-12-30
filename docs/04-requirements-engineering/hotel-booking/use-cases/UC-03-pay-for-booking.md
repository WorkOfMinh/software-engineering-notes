# UC-03 — Pay for a booking

[Overview](../use-cases.md) · [Requirements](../requirements/functional-requirements.md) · [Rules](../requirements/business-rules.md) · [Open questions](../functional-decomposition.md)

**Draft for review.** Examples assume one room per request. Recovery behavior and unresolved policies are proposals. Acceptance examples are unexecuted.

| Field | Definition |
|---|---|
| Goal | Pay the outstanding amount once and see the payment outcome. |
| Actors | Customer (primary), Payment Provider (supporting) |
| Trigger | Customer elects to pay for an existing reservation. |
| Preconditions | The customer may manage the booking. A booking reference and amount due exist. |
| Success | A successful payment is recorded against the correct reservation. UC-02 evaluates booking confirmation separately. |
| Minimum guarantee | An unknown outcome is never presented as a successful payment. |
| Traceability | FR-007, Q03, BR-007 (conditional). SR-010 and FR-016 inform follow-up reconciliation. |

## Main success scenario

1. The customer reviews the booking reference, amount due and currency.
2. The system checks that the booking remains payable and has no unresolved payment attempt.
3. The customer authorizes payment of the displayed amount.
4. The system submits the payment request to the provider under FR-007.
5. The system matches the successful provider result to the attempt, booking, amount and currency.
6. The system records the payment once and displays the paid amount. UC-02 may resume at step 6.

## Alternatives and exceptions

| Branch | Condition | Expected result |
|---|---|---|
| 2a | Already paid | Return the recorded outcome without a new request. |
| 2b | Earlier attempt unresolved | Show pending status and reconcile before another submission. |
| 3a | Customer declines before submission | End without a provider request. |
| 5a | Provider explicitly declines | Report decline. Keep the amount unpaid. |
| 5b | Timeout or unknown outcome | Show pending status. Obtain the provider outcome before retrying. |
| 5c | Reference, amount or currency differs | Withhold paid status and flag the discrepancy. |
| 6a | Repeat notification of recorded success | Return the stored outcome without crediting twice. |
| 6b | Success arrives after booking expiry | Record the payment for review and leave the expired booking unconfirmed. |
| 6c | Local recording fails after provider success | Reconcile the existing attempt before permitting another charge. |

## Acceptance examples

| Case | Given | When | Then |
|---|---|---|---|
| AC-03-01 | Booking B1 owes 220 USD | Provider confirms 220 USD for the matching attempt | Record one payment. Return to UC-02 for eligibility review. |
| AC-03-02 | A request has been sent | Provider response times out | Show pending and send no automatic second charge. |
| AC-03-03 | A pending attempt exists | Customer presses Pay again | Keep a single submission until resolution. |
| AC-03-04 | Payment was recorded | Same provider success is delivered again | The credited total remains 220 USD. |
| AC-03-05 | B1 owes 220 USD | Provider reports 210 USD | Flag mismatch and withhold paid status. |
| AC-03-06 | The booking expired during a timeout | Matching success arrives later | Record the payment for review without confirming the booking. |

## Decisions and coverage gaps

- FR-007 covers submission only. Matching, duplicate outcomes, reconciliation and late success need separate requirements if approved.
- Q03 — finance must decide partial payments, expiry and late-success handling. No automatic refund policy is assumed.
- Verify the provider's actual outcome and reconciliation capabilities before implementation.
