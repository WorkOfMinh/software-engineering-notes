# Hotel booking — Business rules catalog

[Scope](../README.md) · [Function map and Q01–Q08](../functional-decomposition.md) · [Functional requirements and D01–D04](functional-requirements.md) · [Quality targets](non-functional-requirements.md)

**Draft for review.** All rules below are proposals for a fictional hotel. None has been approved. Examples assume one room per request. A night is identified by its starting date in hotel local time. Examples use one currency and exact amounts.

## Proposed rules

| ID | Business rule | Related requirements | Decision |
|---|---|---|---|
| BR-001 | An overnight stay has a departure date strictly later than its arrival date. | FR-003 | D02 |
| BR-002 | A stay consumes capacity from the arrival night through the night before departure. | FR-004, FR-001 | D02 |
| BR-003 | For each category and night, confirmed room demand cannot exceed sellable capacity for that category and night. | FR-001, NFR-005 | D01, Q02 |
| BR-004 | Within the agreed retry window, submissions with the same request reference and unchanged booking details represent one booking intent. | FR-002 | D01 |
| BR-005 | Two different request references with identical guest and stay details are insufficient evidence of a retry. | FR-002 | D01 |
| BR-006 | A quoted stay total equals the sum of nightly prices plus applicable fees and taxes not already included in those prices. | FR-005, NFR-007 | D03 |
| BR-007 | Under a full-payment policy, an unpaid reservation is ineligible for confirmation. | FR-007, FR-018 | Q03 |
| BR-008 | For an eligible cancellation, the refundable balance equals the greater of zero and the amount collected minus prior completed refunds and the applicable cancellation fee. | FR-010, FR-020 | Q04 |
| BR-009 | A zero refundable balance authorizes no refund payment. | FR-020 | Q04 |
| BR-010 | A room awaiting cleaning is ineligible for immediate check-in. | FR-012, FR-013, NFR-006 | Q05 |
| BR-011 | Daily occupancy equals occupied eligible rooms divided by eligible rooms, expressed as a percentage at the agreed daily cutoff. | FR-015 | Q07 |
| BR-012 | When no rooms are eligible, daily occupancy is undefined and is reported as N/A. | FR-015 | Q07 |

BR-007 depends on a policy decision. BR-008 assumes no pending refunds or chargebacks. BR-010 adds a check-in restriction that the current FR catalog does not yet specify. BR-011 and BR-012 describe a daily snapshot only.

## Decision table — Booking submissions

Apply rows from top to bottom. The examples assume valid dates and guest details. A new request must still satisfy the confirmation policy.

| Case | Reference within retry window | Details vs original | Capacity for every night | Proposed outcome |
|---|---|---|---|---|
| A | Previously accepted | Unchanged | Any | Keep the original booking. Create no new record. |
| B | Previously accepted | Changed | Any | Flag a reference conflict for review. Do not silently change the booking. |
| C | New | Any | No | Do not confirm the requested stay. |
| D | New | Any | Yes | Evaluate confirmation eligibility under Q03. |

Case B is a proposed exception for D01. The decision after the retry window expires remains open. A replay after sell-out is still a replay. Test case A with spare capacity as well, since a sold-out room can hide a duplicate-record defect.

## Worked checks

| Check | Input | Expected outcome under the proposals |
|---|---|---|
| Adjacent stays | Only one Deluxe room. Existing stay 10–12 May. New stay 12–14 May. | No shared night. Cleaning readiness remains a separate check. |
| Partial overlap | Same existing stay. New stay 11–13 May. | Both use the night of 11 May. The new stay cannot be confirmed. |
| Concurrent requests | Two distinct eligible requests for the final room on the same dates. | At most one confirmation. A separate single-request test verifies successful booking. |
| Refund preview | Collected 200, previously refunded 40, fee 30. | Refundable balance 130. |
| Fee exceeds balance | Collected 100, previously refunded 80, fee 30. | Balance 0. No refund payment. |
| Occupancy | 50 physical rooms, 5 excluded by the example policy, 36 eligible rooms occupied. | 36 / 45 = 80%. If all rooms are excluded, show N/A. |

## Decisions for reviewers

- **Reception and management — D01, D02, Q02.** Define retry identity, expiry, changed details and same-day stays. Decide how holds and unavailable rooms reduce sellable capacity. Determine whether a room change during a stay is allowed.
- **Finance — D03, Q03, Q04.** Confirm tax inclusion, rounding, deposits, late payments, fee cutoffs and pending refunds. Decide whether to lock the preview amount if the cancellation deadline passes before confirmation.
- **Reception and housekeeping — Q05.** Identify who can release a cleaned room for check-in. Add a check-in requirement if BR-010 is accepted.
- **Management — Q07, D04.** Define eligible rooms and the daily cutoff. Revenue recognition remains open. No revenue rule is assumed here.

## Review reference

[Business Rules Group — The Business Rules Manifesto](https://www.businessrulesgroup.org/brmanifesto.htm)
