# Hotel Booking System — Functional decomposition

[Case study](README.md) · [Stakeholder analysis](stakeholders.md) · [Editable XMind map](diagrams/functional-decomposition.xmind)

**Draft for stakeholder review** · One hotel with 50 rooms across Standard, Deluxe and Suite categories.

![Functional groups and their subfunctions](diagrams/functional-decomposition.png)

## How to read the map

The root represents the booking system. Each F-number identifies a group of related capabilities. Each leaf describes an action that contributes to that group's outcome. The numbers are stable references, independent of execution order. A question mark indicates a proposal awaiting a decision.

For example, F02 answers which rooms are available for the requested dates. F03 checks availability again when the guest submits a booking. Another guest may have booked the last room since the search. F07 tracks the physical room's current condition, which alone cannot establish availability for a future stay.

## Traceability to stakeholder needs

The links below identify where each need is addressed. They do not establish approval or test coverage.

| ID | Function group | Expected outcome | Related needs |
| --- | --- | --- | --- |
| F01 | Customer information | Validated guest details are available for a reservation. | Supporting function. Required fields remain open. |
| F02 | Room search & pricing | The guest can compare available room types and review the total stay cost. | SR-001, SR-002 |
| F03 | Reservations | The guest can retrieve a confirmed booking and competing requests cannot exceed availability. | SR-003, SR-006 |
| F04 | Payments | Staff can compare recorded payment outcomes with gateway transactions. | SR-010 |
| F05 | Cancellations & refunds | The guest sees the expected refund before cancelling. Staff can track the actual refund. | SR-004, SR-010 |
| F06 | Check-in & check-out | Reception can identify today's arrivals and record arrivals and departures. | SR-005 |
| F07 | Room status | Staff can identify rooms awaiting cleaning after check-out. | SR-007, SR-012 |
| F08 | Notifications | The guest receives booking confirmation by email. Delivery failures are visible. | SR-003 |
| F09 | Reports | Staff can review revenue, occupancy, payments and refunds for a selected period. | SR-008, SR-009, SR-010 |
| F10 | Operational monitoring (proposed) | Support staff can identify unresolved processing failures. Ownership is open. | SR-011 |

## Worked example — Last available room

Two guests see the last available Deluxe room for the same dates. Both submit a reservation before either receives a response.

| Group | Review question | Proposed observable result |
| --- | --- | --- |
| F02 | What did the search establish? | One room was available when each search ran. |
| F03 | Can both guests receive confirmed bookings? | At most one booking is confirmed for that remaining room. |
| F08 | Who receives a confirmation email? | Only a guest with a confirmed booking is eligible. |
| F04 | What if the other guest has already paid? | Open decision. Agree on recovery with finance before specifying the payment flow. |

A search result alone gives no guarantee that a room is held. If temporary holds are approved, define when they start, when they expire and how they affect later searches.

## Questions for stakeholder review

| ID | Area | Ask | Decision needed |
| --- | --- | --- | --- |
| Q01 | F01 | Reception | Which guest fields are mandatory at booking and which can wait until check-in? |
| Q02 | F03 | Reservations | Are temporary holds and booking changes supported? What releases held inventory? |
| Q03 | F03, F04 | Finance and reservations | Which payment outcome permits confirmation? How should a successful charge without a booking be resolved? |
| Q04 | F05 | Finance | Which cancellation deadline, time zone and fees determine the refund preview? |
| Q05 | F06, F07 | Reception and housekeeping | Who can mark a room clean? Does that action alone make it ready for check-in? |
| Q06 | F08 | Guest services | Which messages beyond booking confirmation are required? |
| Q07 | F09 | Management | Are cancellation summaries needed? How are out-of-service rooms counted in occupancy? |
| Q08 | F10 | Operations | Does the booking system own incident monitoring or supply events to an external tool? |

## Next step — Functional requirements catalog

Start with a leaf that has a clear stakeholder need. Give each requirement its own ID, link it to the function and stakeholder need, then specify the trigger and an observable outcome.

**FR-001 (draft) · F03 · SR-006**
When two requests compete for the last available room of the same type for the same dates, the system shall confirm at most one of those requests.

**Verification** — Submit two concurrent requests with otherwise valid details. Inspect the stored confirmations for the stay. Two confirmations violate FR-001. Zero confirmations satisfy the upper bound but leave the successful booking scenario unverified. Cover that scenario separately under SR-003.

## Reference

[SEBoK — Functional Architecture](https://sebokwiki.org/wiki/Functional_Architecture)
