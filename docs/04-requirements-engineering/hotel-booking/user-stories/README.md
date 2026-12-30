# Hotel booking — User stories and acceptance criteria

Draft for stakeholder review. Each scenario retains the acceptance ID from its source use case. The four feature files are specifications. They have no automation bindings.

## Backlog

| Story | User outcome | Source | Requirement coverage | Acceptance examples |
|---|---|---|---|---|
| US-01 | As a customer, I want to see room categories that fit my party for the entire stay so that I can avoid choosing an unusable room. | [UC-01](../use-cases/UC-01-search-rooms-and-prices.md) | FR-003, FR-004 | [AC-01-02, AC-01-03, AC-01-04, AC-01-05](UC-01-search-rooms-and-prices.feature) |
| US-02 | As a customer, I want to see the total for all nights before booking so that I can compare the real cost. | [UC-01](../use-cases/UC-01-search-rooms-and-prices.md) | FR-005 | [AC-01-01](UC-01-search-rooms-and-prices.feature) |
| US-03 | As a receptionist, I want to accept bookings within remaining capacity so that I can avoid promising the same room twice. | [UC-02](../use-cases/UC-02-reserve-room.md) | FR-001, FR-018 | [AC-02-01, AC-02-02](UC-02-reserve-room.feature) |
| US-04 | As a customer, I want to recover my original booking after resubmitting so that I can avoid a duplicate booking or charge. | [UC-02](../use-cases/UC-02-reserve-room.md) | FR-002, FR-006 | [AC-02-03, AC-02-04](UC-02-reserve-room.feature) |
| US-05 | As a receptionist, I want to identify failed confirmation emails without losing the reservation so that I can follow up with guests. | [UC-02](../use-cases/UC-02-reserve-room.md) | FR-008, FR-019 | [AC-02-05](UC-02-reserve-room.feature) |
| US-06 | As a customer, I want to see a pending payment when the provider is silent so that I can avoid paying twice. | [UC-03](../use-cases/UC-03-pay-for-booking.md) | FR-007 (submission only) | [AC-03-02, AC-03-03](UC-03-pay-for-booking.feature) |
| US-07 | As a finance officer, I want to credit each matching payment once so that I can keep the balance accurate. | [UC-03](../use-cases/UC-03-pay-for-booking.md) | FR-007, FR-016 (partial) | [AC-03-01, AC-03-04, AC-03-05](UC-03-pay-for-booking.feature) |
| US-08 | As a finance officer, I want to identify payments received after expiry so that I can resolve charges without restoring an expired booking. | [UC-03](../use-cases/UC-03-pay-for-booking.md) | Q03, catalog gap | [AC-03-06](UC-03-pay-for-booking.feature) |
| US-09 | As a customer, I want to review the refund before deciding so that I can understand the financial effect of cancellation. | [UC-04](../use-cases/UC-04-cancel-reservation.md) | FR-010 | [AC-04-01, AC-04-05](UC-04-cancel-reservation.feature) |
| US-10 | As a customer, I want to cancel once and receive the approved refund when due so that I can avoid duplicate refunds. | [UC-04](../use-cases/UC-04-cancel-reservation.md) | FR-020, proposed FR-022 | [AC-04-02, AC-04-03, AC-04-04](UC-04-cancel-reservation.feature) |

## INVEST review

Y means the draft meets the criterion in this exercise. C means conditional. The columns cover Independent, Negotiable, Valuable, Estimable, Small and Testable. Each open decision affects estimation. Testability refers to the specified examples under their stated assumptions.

| Story | I | N | V | E | S | T | Clarify before estimation |
|---|---|---|---|---|---|---|---|
| US-01 | Y | Y | Y | C | Y | Y | D02 and room changes |
| US-02 | C | Y | Y | C | Y | Y | D03 tax and rounding |
| US-03 | C | Y | Y | C | C | Y | D01 and Q03 |
| US-04 | C | Y | Y | C | Y | Y | D01 retry window |
| US-05 | C | Y | Y | C | Y | Y | Confirm staff visibility |
| US-06 | C | Y | Y | C | Y | Y | Q03 and provider lookup |
| US-07 | C | Y | Y | C | C | Y | Provider reference and discrepancy policy |
| US-08 | C | Y | Y | C | Y | Y | Q03 late settlement |
| US-09 | Y | Y | Y | C | Y | Y | Q04 fee lock |
| US-10 | C | Y | Y | C | C | Y | Q04 and UC-05 timing |

- US-02 needs a selected stay. Use a fixed search result to review pricing separately.
- US-03, US-04 and US-05 share booking state. Split the paid exception from capacity control if finance review expands US-03.
- US-06 through US-08 need provider outcomes. Split mismatch handling from successful crediting in US-07 if the reconciliation workflow grows.
- US-10 depends on a validated preview. Separate cancellation persistence from provider submission if UC-05 runs later.

## Review pairs

Compare AC-02-01 with AC-02-02. Rejecting every request satisfies the upper bound but fails the single-request example. Compare AC-03-03 with AC-03-04. One protects against a repeated user action and the other against a repeated provider message.

All stays use a single room. Refund examples assume no pending refunds or chargebacks. All dates within a scenario refer to the same year. Q03 and Q04 remain open. No claim of full coverage is made for the 13 use cases.

[Requirements](../requirements/functional-requirements.md) · [Business rules](../requirements/business-rules.md) · [INVEST](https://agilealliance.org/glossary/invest/) · [Gherkin](https://cucumber.io/docs/gherkin/reference/)
