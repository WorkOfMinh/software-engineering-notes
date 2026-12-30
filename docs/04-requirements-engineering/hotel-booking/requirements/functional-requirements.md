# Hotel booking — Functional requirements catalog

[Scope](../README.md) · [Stakeholders](../stakeholders.md) · [Function map](../functional-decomposition.md)

Working draft for review. Priorities are proposed for this exercise. Open items need a decision before acceptance. Q01–Q08 refer to the function map. Scope references point to sections of the case study. This first pass covers all ten groups, with selected behaviors per group.

| ID | Group | Source | Priority | Requirement | Verification example |
|---|---|---|---|---|---|
| FR-001 | F03 | SR-006 (open) | Must | When two requests compete for the last room of the same category for identical dates, the system shall confirm at most one request. | Submit distinct requests concurrently. Count confirmed bookings. Also run FR-018. |
| FR-002 | F03 | SR-006 (open) | Must | When a previously accepted request is submitted again with the same request reference and unchanged details, the system shall create no additional reservation. | Start with two rooms free. Replay the first request. Verify one record for that reference. |
| FR-003 | F02 | SR-001, D02 | Must | If departure is on or before arrival, then the system shall reject the search. | Try equal dates and reversed dates. |
| FR-004 | F02 | SR-001 | Must | When a valid search is submitted, the system shall list exactly the categories that accommodate the party and have availability for every requested night. | Search for two nights. Exclude a category sold out on night two. Include a suitable category free both nights. |
| FR-005 | F02 | SR-002, D03 | Must | Before booking submission, the system shall display the total price for the selected stay under the applicable pricing rules. | With nightly prices of 100 and 120 and no fees or taxes, expect 220 in the quoted currency. |
| FR-006 | F03 | Scope §6 | Must | When a booking request is accepted, the system shall create one reservation record for that request. | Submit once and inspect the stored reservation. |
| FR-007 | F04 | Scope §7, Q03 | Must | When a customer initiates payment, the system shall submit a payment request for the amount due to the payment provider. | Inspect the request received by a test provider against an agreed amount due. |
| FR-008 | F08 | SR-003 | Should | When a reservation is confirmed, the system shall submit a confirmation email containing the booking reference to the email provider for the recorded guest address. | Compare the recipient and reference in the outgoing message with the reservation. |
| FR-009 | F01 | Scope §6, Q01 | Must | If a required guest field is missing, then the system shall identify that field to the customer. | Omit each agreed mandatory field in turn. |
| FR-010 | F05 | SR-004, Q04 | Must | Before the customer confirms an eligible cancellation, the system shall display the refund amount calculated under the applicable policy. | Use a fully paid stay of 200 with an agreed fee of 30. Expect 170 before confirmation. |
| FR-011 | F06 | SR-005 | Must | When reception selects a hotel business date, the system shall list reservations expected to arrive on that date. | Compare arrivals on two adjacent dates and exclude cancelled bookings. |
| FR-012 | F07 | SR-007, Q05 | Should | After check-out, the system shall allow reception to mark the vacated room as awaiting cleaning. | Change the status and retrieve the room again. |
| FR-013 | F07 | SR-012 | Should | When housekeeping requests the cleaning queue, the system shall list exactly the rooms marked as awaiting cleaning. | Mark one room awaiting cleaning and another ready. Expect only the first. |
| FR-014 | F09 | SR-008, D04 | Should | When management selects a reporting period, the system shall display revenue for that period under the agreed recognition rule. | Compare the report with a ledger fixture containing transactions inside and outside the period. |
| FR-015 | F09 | SR-009, Q07 | Should | When management selects a date, the system shall display the occupancy rate for that date under the agreed room eligibility rule. | With 40 occupied rooms and 50 eligible rooms, expect 80%. |
| FR-016 | F09 | SR-010 | Should | When finance reviews transactions, the system shall identify payment and refund records whose amounts differ from the corresponding provider records. | Include a matching payment and a mismatched refund. Flag only the refund. |
| FR-017 | F10 | SR-011, Q08 | Pending | If internal monitoring is selected, the system shall allow IT administrators to view unresolved operational incidents. | Given one resolved and one unresolved incident, verify the unresolved list. |
| FR-018 | F03 | SR-003, Q03 | Must | When an accepted reservation meets all agreed confirmation conditions and capacity is available, the system shall mark it confirmed. | Use one eligible booking with all conditions met. Verify its confirmed status. |
| FR-019 | F08 | Scope §7 | Should | If the email provider rejects a confirmation message, then the system shall record the failed submission against the reservation. | Simulate rejection and retrieve the failure by booking reference. |
| FR-020 | F05 | Scope §6, Q04 | Must | When a cancellation with a positive approved refund is confirmed, the system shall submit the approved refund amount to the payment provider. | Compare the submitted amount with the approved refund for that cancellation. |

## Decisions to record

| ID | Reviewers | Question | Affected requirements |
|---|---|---|---|
| D01 | Reception and hotel manager | Does SR-006 cover retries, overbooking or both? What identifies a retry and for how long? | FR-001, FR-002 |
| D02 | Hotel manager | Are same-day stays permitted? | FR-003 |
| D03 | Finance and hotel manager | Which taxes, fees and rounding rules apply? | FR-005 |
| D04 | Finance and hotel manager | Which date determines revenue and how are refunds recognized? | FR-014 |

## Review notes

- FR-001 and FR-002 need different fixtures. A sold-out hotel can mask a missing retry check.
- FR-018 catches a system that rejects every booking while satisfying the upper bound in FR-001.
- FR-008 verifies submission. Evidence of guest receipt depends on the provider's delivery capabilities.
- Remaining work includes multi-room bookings, partial date overlaps, late payment confirmations, check-out handling and missing reconciliation records.

[Review reference — NASA requirements checklist](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/)
