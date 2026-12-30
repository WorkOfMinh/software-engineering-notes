# UC-04 — Cancel a reservation

[Overview](../use-cases.md) · [Requirements](../requirements/functional-requirements.md) · [Rules](../requirements/business-rules.md)

**Draft for review.** FR-010 covers the preview. FR-020 governs a positive approved refund. Cancellation persistence, retry behavior and recovery below are proposals for review.

| Field | Definition |
|---|---|
| Goal | End an eligible reservation after reviewing the refund amount. |
| Primary actor | Customer |
| Trigger | The customer requests cancellation of a selected reservation. |
| Preconditions | The reservation exists and the customer is authorized to manage it. Eligibility is checked during the flow. |
| Success | The reservation is cancelled. The customer can distinguish cancellation from refund settlement. |
| Minimum guarantee | Viewing a preview alone never cancels a booking or requests money. |
| Related decisions | Q04, BR-008, BR-009, SR-004 |
| Related interaction | UC-05 involves the Payment Provider. No direct provider interaction is required for a zero refund. |

## Main success scenario

1. The customer requests cancellation.
2. The system checks the current reservation state and applicable cancellation policy.
3. The system displays the cancellation fee and refundable amount before confirmation (FR-010). This scenario assumes a positive approved amount.
4. The customer confirms the displayed terms.
5. The system rechecks eligibility and the quoted terms.
6. The system records the cancellation and the approved amount due.
7. The system shows the cancelled status and the outstanding refund amount. UC-05 handles submission under FR-020. The timing of that handoff is open.

## Alternatives and exceptions

| Branch | Condition | Expected result |
|---|---|---|
| 2a | Policy prohibits cancellation | Give the reason. Keep the reservation unchanged. |
| 3a | Eligible, refund is zero | Show zero. Continue with confirmation. After cancellation, skip UC-05 (BR-009). |
| 4a | Customer declines | End without a cancellation or refund request. |
| 5a | Fee changed before confirmation | Proposed policy — show the new amount and require fresh confirmation. Q04 remains open. |
| 5b | A prior attempt already cancelled this booking | Return the stored outcome. Do not create another refund obligation. |
| 6a | Cancellation cannot be saved | Do not launch UC-05. Report the failure if the failed write is confirmed. If the outcome is unknown, retrieve the stored state before retrying. |
| 7a | Provider response is unknown during UC-05 | Keep the cancellation recorded. Mark the refund for reconciliation before resubmission. Do not claim settlement. |

## Acceptance examples

Assume one currency, no chargebacks and no pending refunds at the start.

| Case | Given | When | Then |
|---|---|---|---|
| AC-04-01 | Collected 200, previously refunded 40, fee 30 | Customer requests a preview | Show 130. Reservation remains active. No submission. |
| AC-04-02 | Unchanged approved preview of 130 | Customer confirms | Record cancellation and 130 due. Verify one submission for 130 when UC-05 runs. |
| AC-04-03 | Collected 100, previously refunded 80, fee 30, cancellation allowed | Customer confirms the zero preview | Record cancellation with no provider request. |
| AC-04-04 | A cancellation was already saved | Customer repeats confirmation | One cancellation and no additional refund obligation. |
| AC-04-05 | Preview 130 changes to 110 | Customer confirms the expired preview | Under the proposed policy, show 110 and wait for a new decision. |

## Decision log for review

- **Reception** — What counts as an eligible booking and when does inventory become available again?
- **Finance** — Is the fee locked at preview or recalculated at confirmation? Who approves exceptional refunds?
- **Operations** — Does UC-05 start inside UC-04 or independently after cancellation? Only the first option is a candidate for an extension at the point immediately after step 6.

## Candidate requirement for the catalog

**FR-022 (proposed)** — When an authorized customer confirms an eligible cancellation under unchanged terms, the system shall persist the reservation status as Cancelled.

FR-021 remains reserved for the earlier check-in proposal. Neither proposal changes the current catalog of 20 requirements.
