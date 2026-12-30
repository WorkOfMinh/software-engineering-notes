# Hotel booking — Non-functional requirements

[Case study](../README.md) · [Stakeholders](../stakeholders.md) · [Functional requirements](functional-requirements.md)

**Draft for review.** All targets and workloads are proposed exercise assumptions. No measurements have been taken. Links identify affected behavior. They do not imply stakeholder approval.

## Proposed acceptance targets

| ID | Quality | Related work | The system shall… | Evidence to collect |
|---|---|---|---|---|
| NFR-001 | Search latency | FR-004, SR-001 | return correct availability results within 2 seconds for at least 95% of searches in profile A. | Request log with elapsed time and expected vs actual categories. |
| NFR-002 | Search reliability | FR-004, SR-001 | return correct availability results within 10 seconds for at least 99.9% of searches in profile A. | Count incorrect results, timeouts and errors as failures. |
| NFR-003 | Reporting latency | FR-014, BO-05 | return a correct 30-day revenue report within 5 seconds in at least 19 of 20 profile B runs. | Compare totals to the approved ledger fixture and record timings. |
| NFR-004 | Search availability | STK-05, FR-004 | pass at least 99.9% of scheduled search probes in each rolling 30-day window under profile C. | Retain scheduled timestamps, outcomes and missing probes. |
| NFR-005 | Reservation integrity | FR-001, BO-02 | produce zero excess confirmations across 100 independent races in profile D. | Save the two request references and confirmed record count for each race. |
| NFR-006 | Status freshness | FR-012, FR-013, SR-012 | show a committed cleaning-status change in the housekeeping queue within 5 seconds in at least 99 of 100 profile E trials. | Record commit and first visible update times. |
| NFR-007 | Usability | FR-004, FR-005, BO-01 | enable at least 9 of 10 first-time users to find the correct stay total unaided within 2 minutes in profile F. | Record elapsed time, reported total and assistance per participant. |

## Verification profiles

Use a controlled test property with 50 rooms across Standard, Deluxe and Suite. Record the build, environment, dataset version and test date. Use synthetic guest data.

- **A — Search load.** Send 5 valid searches per second for 10 minutes after a 1-minute warm-up. Alternate equally between known available and sold-out dates. Keep inventory fixed. Measure from client submission to receipt of the complete response. Include all 3,000 measured attempts in both denominators. A correct empty result for a sold-out date counts as success.
- **B — Reports.** Seed 5,000 ledger entries, including refunds and entries outside the period. Run 20 sequential requests under the same environment settings. Measure from submission to receipt of the complete report. Agree on D04 before fixing expected totals.
- **C — Availability.** Run one external probe per minute against a controlled search with a known result. Require a correct response within 10 seconds. Include maintenance and missing probes in the failure count. Evaluate each day over the preceding 43,200 scheduled minutes. At most 43 failed probes pass. This measures the search path only.
- **D — Last room.** Reset to one available Deluxe room for each race. Release two distinct eligible requests together for identical dates. Count persisted confirmations after both finish. Verify FR-018 separately with a single eligible request to detect blanket rejection. Confirm D01 and Q03 before acceptance.
- **E — Cleaning queue.** Use separate reception and housekeeping sessions. For each trial, start with a checked-out room absent from the queue. Mark it awaiting cleaning and refresh the queue every second for 10 seconds. Measure with a common clock. Missing updates fail. Reset between trials. Confirm Q05 first.
- **F — Price discovery.** Give each participant the same dates, party size and category on the same desktop setup. Start at the search page and stop when the participant states the total. Count incorrect answers, assistance and timeouts as failures. Confirm D03 before setting the expected price.

## Worked decision

Of 3,000 searches, 2,900 return correct results within 2 seconds, 95 more return correct results between 2 and 10 seconds, and 5 time out.

| Check | Calculation | Outcome |
|---|---|---|
| NFR-001 | 2,900 / 3,000 = 96.67% | Pass |
| NFR-002 | 2,995 / 3,000 = 99.83% | Fail |

These are illustrative counts. The same run can meet its speed target while missing the reliability target.

## Decisions before approval

- Reception and IT should validate peak traffic and the maintenance policy. Room count alone cannot establish peak request volume.
- Management should confirm the report workload. BO-05 includes staff preparation time beyond the report request.
- Reception should confirm the complete booking task for BO-01. Profile F measures price discovery only.
- Finance and IT should define recovery and reconciliation objectives after agreeing on late payment handling.

[Measurement reference — Google SRE, Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
