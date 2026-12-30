# UC-02 — Reserve a room

[Overview](../use-cases.md) · [Requirements](../requirements/functional-requirements.md) · [Rules](../requirements/business-rules.md) · [Open questions](../functional-decomposition.md)

**Draft for review.** Examples assume one room per request. Recovery behavior and unresolved policies are proposals. Acceptance examples are unexecuted.

| Field | Definition |
|---|---|
| Goal | Obtain one confirmed reservation for the selected stay. |
| Actors | Customer (primary), Email Provider (supporting) |
| Trigger | Customer submits a selected stay and guest details. |
| Preconditions | A quoted stay exists. A quote alone does not reserve capacity. |
| Success | One confirmed reservation has a retrievable reference. Email delivery is tracked separately. |
| Minimum guarantee | A replay of an accepted request within the agreed window creates no additional booking. |
| Traceability | SR-003, SR-006 · FR-001, FR-002, FR-006, FR-008, FR-009, FR-018, FR-019 · BR-003–BR-007 · [NFR-005](../requirements/non-functional-requirements.md) |

## Main success scenario

1. The customer submits the quoted stay, guest details and a request reference.
2. The system checks whether the reference identifies an earlier accepted request.
3. For a new request, the system validates required guest fields, current price and capacity.
4. The system records one accepted reservation and gives it a booking reference.
5. Under the proposed full-payment policy, the customer completes UC-03 for that reference.
6. The system rechecks confirmation conditions and capacity and confirms the reservation without exceeding sellable inventory.
7. The system shows the booking reference and submits a confirmation email to the provider.

## Alternatives and exceptions

| Branch | Condition | Expected result |
|---|---|---|
| 2a | Same reference and unchanged details within the retry window | Return the current stored outcome, including a pending status if applicable. Skip new booking and payment. |
| 2b | Same reference but changed details | Flag a conflict. Preserve the original booking. |
| 3a | A mandatory guest field is absent | Identify the field and allow correction. |
| 3b | Price has changed or capacity is gone | Request acceptance of a revised quote or offer another search before charging. |
| 5a | Payment is pending or declined | Leave the reservation unconfirmed. Follow UC-03 and the agreed expiry policy. |
| 6a | Payment succeeded but capacity was lost | Withhold confirmation. Refer the paid booking for resolution under Q03. |
| 7a | Email provider rejects submission | Record the rejection against the confirmed booking. Preserve confirmation. |

## Acceptance examples

| Case | Given | When | Then |
|---|---|---|---|
| AC-02-01 | One room and all conditions satisfied | One eligible booking completes | Exactly one confirmation is stored. |
| AC-02-02 | One room and two distinct eligible requests | Submit concurrently | At most one confirmation is stored. Inspect any paid but unconfirmed outcome. |
| AC-02-03 | Two rooms initially free | Replay an accepted request unchanged within the window | Keep one reservation and start no second payment. |
| AC-02-04 | An accepted request exists | Reuse its reference with changed dates | Report conflict and preserve original dates. |
| AC-02-05 | A confirmed reservation exists | Provider rejects its email | Keep the confirmed status and record the failed submission. |

## Decisions and coverage gaps

- Q01, Q02 and D01 — agree guest fields, retry window and whether pending bookings hold capacity.
- Q03 — full payment before confirmation is illustrative. Define the remedy for a paid booking without capacity. FR-001 alone cannot resolve that case.
- A pending record at step 4 permits UC-03 to begin without requiring an already confirmed booking.
