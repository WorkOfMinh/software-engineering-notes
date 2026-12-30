# Hotel booking — Guest user flows

[Sitemap](../information-architecture/README.md) · [Stories](../user-stories/README.md) · [Editable diagrams](user-flows.drawio)

Draft for review. Follow the central path downward. Amber diamonds are decisions. Coral boxes show alternatives, exits or recovery actions. Green ends the current flow. A side branch ends the illustrated attempt. Recovery instructions below explain where to resume.

| Flow | Entry in sitemap | Related stories | Review decision |
|---|---|---|---|
| UF-01 | Find a room | US-01, US-02 | D02, D03 |
| UF-02 | Book a room | US-03, US-04 | D01, Q01, Q02 |
| UF-03 | Book a room / Payment or Manage booking / Payment status | US-03, US-05–08 | Q03 |
| UF-04 | Manage booking / Cancel & review refund | US-09, US-10 | Q04 |

## UF-01 — Search and compare

[UC-01](../use-cases/UC-01-search-rooms-and-prices.md) · Return to search after correcting the input or changing dates. Retry a failed lookup with the same criteria. An unavailable price prevents submission of that offer. A quote creates no hold.

![Search flow](UF-01.png)

## UF-02 — Reserve a room

[UC-02](../use-cases/UC-02-reserve-room.md) · Compare the submitted reference with accepted requests inside the retry window before checking remaining capacity. A changed replay preserves the original reservation. For a revised price obtain fresh approval before resubmission. A pending record lets UF-03 start without confirming the room.

![Reservation flow](UF-02.png)

## UF-03 — Pay and confirm

[UC-03](../use-cases/UC-03-pay-for-booking.md) · The main path assumes full payment before confirmation. After a timeout, show payment status. Resume at result verification when a definitive response arrives. Do not submit another payment while the outcome is unknown. Duplicate success leaves the credited total unchanged. Expiry or lost capacity after payment requires review. A failed email does not reverse confirmation.

![Payment flow](UF-03.png)

## UF-04 — Cancel and review refund

[UC-04](../use-cases/UC-04-cancel-reservation.md) · A repeat retrieves the saved cancellation. A changed fee returns to the preview for new consent. If saving is uncertain, retrieve the stored outcome before retrying. After a saved cancellation the booking stays cancelled even if refund settlement fails. The handoff to UC-05 may run later. Guest-visible tracking is proposed.

![Cancellation flow](UF-04.png)

## Walkthroughs for review

1. AC-02-03 — Replay an accepted request while spare capacity remains. Verify that no duplicate reservation or payment is created. As an additional walkthrough, repeat after sell-out to verify that the original booking is retrieved before capacity checks.
2. AC-03-02 and AC-03-03 — Simulate a timeout, then press Pay again. Verify one submission and a pending status.
3. AC-04-03 — Confirm an eligible cancellation with zero refundable balance. Verify no provider request.
4. AC-04-05 — Change the preview from 130 to 110. Verify that the guest must agree again under the proposed policy.

These are proposed walkthroughs. No usability sessions or live transactions have been run.

[Diagram reference — draw.io](https://www.drawio.com/docs/best-practice/process-map-flowchart/)
