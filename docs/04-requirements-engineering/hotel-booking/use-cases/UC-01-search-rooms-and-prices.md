# UC-01 — Search rooms and prices

[Overview](../use-cases.md) · [Requirements](../requirements/functional-requirements.md) · [Rules](../requirements/business-rules.md) · [Open questions](../functional-decomposition.md)

**Draft for review.** Examples assume one room per request. Recovery behavior and unresolved policies are proposals. Acceptance examples are unexecuted.

| Field | Definition |
|---|---|
| Goal | Compare suitable rooms and review the full stay price. |
| Primary actor | Customer |
| Trigger | Customer submits dates and party size. |
| Preconditions | The search service has a configured hotel and room categories. Input validity is checked during the flow. |
| Success | The customer sees eligible categories and their quoted totals, or an explicit empty result. |
| Minimum guarantee | A search creates no booking or hold. |
| Traceability | SR-001, SR-002 · FR-003, FR-004, FR-005 · BR-001, BR-002, BR-003, BR-006 |
| Quality | [NFR-001, NFR-002, NFR-004, NFR-007](../requirements/non-functional-requirements.md) |

## Main success scenario

1. The customer supplies arrival, departure and number of guests.
2. The system checks the dates and party size under the overnight-stay assumption.
3. The system identifies categories that fit the party and have sellable capacity every requested night.
4. The system calculates each total from nightly rates and applicable taxes and fees.
5. The customer reviews the available categories and totals. A later submission starts UC-02.

## Alternatives and exceptions

| Branch | Condition | Expected result |
|---|---|---|
| 2a | Departure is on or before arrival | Reject the search and request corrected dates under D02. |
| 2b | Party size is zero | Request a positive guest count. This validation needs a catalog entry. |
| 3a | No category qualifies | Return an empty result for the requested dates. |
| 3b | Availability lookup fails | Explain that availability is unknown. Do not report a sell-out. |
| 4a | A mandatory fee is unknown | Mark the affected price unavailable and withhold a final quote. |

## Acceptance examples

| Case | Given | When | Then |
|---|---|---|---|
| AC-01-01 | Nights cost 100 and 120 with no extras | Search 10–12 May | Show 220 for the eligible category. |
| AC-01-02 | Arrival and departure are both 10 May | Submit search | Reject under the overnight policy. |
| AC-01-03 | Only the night of 11 May is sold out | Search 10–12 May | Exclude that category. |
| AC-01-04 | A prior stay ends on 10 May and all later nights are free | Search 10–12 May | The prior stay does not block the search. |
| AC-01-05 | Only rooms for two are available | Search for three guests | Return no eligible category under the single-room assumption. |

## Decisions and coverage gaps

- D02 and D03 — confirm day stays, tax inclusion and rounding.
- Q02 — decide how holds affect search. Consecutive nights with different physical rooms need a room-change policy.
- Add explicit behavior for unavailable prices and failed lookups if accepted.
