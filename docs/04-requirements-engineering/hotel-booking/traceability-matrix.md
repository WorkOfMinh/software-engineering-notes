# Hotel booking — Requirements traceability matrix

[Scope](README.md) · [Stakeholders](stakeholders.md) · [Functions](functional-decomposition.md) · [Use cases](use-cases.md) · [Stories](user-stories/README.md) · [Flows](user-flows/README.md)

**Review snapshot.** 20 functional requirements, 10 stories and 21 written scenarios. No execution results are claimed. Source IDs come from the [FR catalog](requirements/functional-requirements.md). Links to [rules](requirements/business-rules.md) and [quality targets](requirements/non-functional-requirements.md) indicate related constraints.

## Forward review

Direct means at least one Then step checks the core behavior. Partial means the example depends on or resembles the behavior but misses a key assertion. Missing means no matching scenario was found. Pending marks a scope decision. A direct example can still leave boundaries untested.

| FR | Group | Source | Use case | Rules | NFR | Evidence | Example or gap |
|---|---|---|---|---|---|---|---|
| FR-001 | F03 | SR-006 (open) | UC-02 | BR-003 | NFR-005 | Direct | AC-02-02 Last room, distinct requests. Pair with FR-018. |
| FR-002 | F03 | SR-006 (open) | UC-02 | BR-004, BR-005 | — | Direct | AC-02-03 An unchanged replay leaves one reservation. |
| FR-003 | F02 | SR-001, D02 | UC-01 | BR-001 | — | Direct | AC-01-02 Same-day rejection covered. Add reversed dates. |
| FR-004 | F02 | SR-001 | UC-01 | BR-002, BR-003 | NFR-001, NFR-002, NFR-004, NFR-007 | Direct | AC-01-03, AC-01-04, AC-01-05 Add a mixed result with several eligible categories. |
| FR-005 | F02 | SR-002, D03 | UC-01 | BR-006 | NFR-007 | Direct | AC-01-01 Add taxes and fees after D03. |
| FR-006 | F03 | Scope §6 | UC-02 | — | — | Partial | AC-02-03 Assert exactly one new record immediately after initial acceptance. |
| FR-007 | F04 | Scope §7, Q03 | UC-03 | BR-007 | — | Partial | AC-03-01 Assert outgoing amount, currency and reference before provider response. |
| FR-008 | F08 | SR-003 | UC-02 | — | — | Partial | AC-02-05 Verify the outgoing recipient and booking reference. |
| FR-009 | F01 | Scope §6, Q01 | UC-02 | — | — | Missing | Omit each required field after Q01. Check the field is identified. |
| FR-010 | F05 | SR-004, Q04 | UC-04 | BR-008, BR-009 | — | Direct | AC-04-01 Check preview separately from final settlement. |
| FR-011 | F06 | SR-005 | UC-06 | — | — | Missing | Compare two dates and exclude cancellations. |
| FR-012 | F07 | SR-007, Q05 | UC-09 | BR-010 | NFR-006 | Missing | Persist awaiting-cleaning state after checkout. |
| FR-013 | F07 | SR-012 | UC-10 | BR-010 | NFR-006 | Missing | Include waiting rooms and exclude ready rooms. |
| FR-014 | F09 | SR-008, D04 | UC-12 | — | NFR-003 | Missing | Check reporting cutoff after D04. |
| FR-015 | F09 | SR-009, Q07 | UC-13 | BR-011, BR-012 | — | Missing | Include zero eligible rooms and the daily cutoff. |
| FR-016 | F09 | SR-010 | UC-11 | — | — | Partial | AC-03-05 Finance must compare stored payments and refunds against provider records. |
| FR-017 | F10 | SR-011, Q08 | — | — | — | Pending | Q08 pending. Assign an actor only if internal monitoring is selected. |
| FR-018 | F03 | SR-003, Q03 | UC-02 | BR-003, BR-007 | — | Direct | AC-02-01 A single eligible request must succeed. |
| FR-019 | F08 | Scope §7 | UC-02 | — | — | Direct | AC-02-05 Record failed email submission and preserve confirmation. |
| FR-020 | F05 | Scope §6, Q04 | UC-04, UC-05 | BR-008, BR-009 | — | Direct | AC-04-02 Verify one provider submission for the approved amount. |

**Totals** — 9 direct, 4 partial, 6 missing and 1 pending. NFR-004 measures the search path under FR-004. It does not establish an internal incident dashboard under FR-017. The catalog verification examples are separate from the Gherkin inventory.

## Reverse review

The scenario tags identify the story. The FR links below are a manual review of the expected outcomes. Proposed IDs remain outside the 20-row baseline.

| Scenario | Story | Source case | Flow | Catalog relationship or proposed gap |
|---|---|---|---|---|
| [AC-01-01](user-stories/UC-01-search-rooms-and-prices.feature) | US-02 | UC-01 | UF-01 | FR-005 (direct) |
| [AC-01-02](user-stories/UC-01-search-rooms-and-prices.feature) | US-01 | UC-01 | UF-01 | FR-003 (direct) |
| [AC-01-03](user-stories/UC-01-search-rooms-and-prices.feature) | US-01 | UC-01 | UF-01 | FR-004 (direct) |
| [AC-01-04](user-stories/UC-01-search-rooms-and-prices.feature) | US-01 | UC-01 | UF-01 | FR-004 (direct) |
| [AC-01-05](user-stories/UC-01-search-rooms-and-prices.feature) | US-01 | UC-01 | UF-01 | FR-004 (direct) |
| [AC-02-01](user-stories/UC-02-reserve-room.feature) | US-03 | UC-02 | UF-02 | FR-018 (direct) |
| [AC-02-02](user-stories/UC-02-reserve-room.feature) | US-03 | UC-02 | UF-02 | FR-001 (direct) |
| [AC-02-03](user-stories/UC-02-reserve-room.feature) | US-04 | UC-02 | UF-02 | FR-002 (direct), FR-006 (partial) |
| [AC-02-04](user-stories/UC-02-reserve-room.feature) | US-04 | UC-02 | UF-02 | Define changed-reference conflict handling under D01. |
| [AC-02-05](user-stories/UC-02-reserve-room.feature) | US-05 | UC-02 | UF-03 | FR-008 (partial), FR-019 (direct) |
| [AC-03-01](user-stories/UC-03-pay-for-booking.feature) | US-07 | UC-03 | UF-03 | FR-007 (partial) |
| [AC-03-02](user-stories/UC-03-pay-for-booking.feature) | US-06 | UC-03 | UF-03 | Proposed FR-027, unknown payment outcome. |
| [AC-03-03](user-stories/UC-03-pay-for-booking.feature) | US-06 | UC-03 | UF-03 | Proposed FR-027, block a second submission while pending. |
| [AC-03-04](user-stories/UC-03-pay-for-booking.feature) | US-07 | UC-03 | UF-03 | Proposed FR-028, repeated provider outcome. |
| [AC-03-05](user-stories/UC-03-pay-for-booking.feature) | US-07 | UC-03 | UF-03 | FR-016 (partial) |
| [AC-03-06](user-stories/UC-03-pay-for-booking.feature) | US-08 | UC-03 | UF-03 | Proposed FR-029, late payment after expiry. |
| [AC-04-01](user-stories/UC-04-cancel-reservation.feature) | US-09 | UC-04 | UF-04 | FR-010 (direct) |
| [AC-04-02](user-stories/UC-04-cancel-reservation.feature) | US-10 | UC-04 | UF-04 | FR-020 (direct) |
| [AC-04-03](user-stories/UC-04-cancel-reservation.feature) | US-10 | UC-04 | UF-04 | BR-009, no refund request at zero. Complement to FR-020. |
| [AC-04-04](user-stories/UC-04-cancel-reservation.feature) | US-10 | UC-04 | UF-04 | Specify cancellation replay separately from proposed FR-022. |
| [AC-04-05](user-stories/UC-04-cancel-reservation.feature) | US-09 | UC-04 | UF-04 | Q04, renewed consent after fee changes. |

## Review findings

1. **Fixture mismatch.** AC-02-03 starts with two rooms and one accepted request. The original UF-02 walkthrough labeled a sold-out variation with the same ID. Keep the spare-capacity example to expose duplicate creation. Record a separate sold-out replay case to verify the order of checks.
2. **Related checks with different outcomes.** FR-001 limits concurrent confirmations. FR-018 requires a successful eligible booking. FR-002 handles repeated intent. These three requirements serve distinct purposes.
3. **Scope gaps.** UC-07 and UC-08 still lack core check-in and check-out requirements. FR-021 and FR-022 remain proposals. FR-023–029 are discussion candidates only. Q08 controls the fate of FR-017.
4. **Quality evidence.** The seven NFR targets require separate measurement or inspection. A single booking race does not establish NFR-005 over 100 trials.
5. **Next review.** Add an explicit outgoing payment check for FR-007 and a missing-field example for FR-009. Review staff workflows UC-06–13 separately. The guest flows cover a subset of operations.

[Method reference — NASA SWE-052, Bidirectional Traceability](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability)
