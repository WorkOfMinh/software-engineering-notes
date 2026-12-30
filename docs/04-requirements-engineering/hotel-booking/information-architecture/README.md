# Hotel booking — Information architecture

[Case study](../README.md) · [Use case overview](../use-cases.md) · [Stories](../user-stories/README.md) · [Edit sitemap](sitemap.drawio)

![Guest and staff navigation](sitemap.png)

## Navigation decisions

This draft groups content by audience and task. Each leaf represents a page or a section that could share a screen with related content. The system root is conceptual. Guests enter the guest website directly. Staff enter a proposed role-specific workspace.

| Area | Entry point and destinations | Related work |
|---|---|---|
| Find a room | Start with dates and party size. Compare room categories and stay totals. | UC-01, US-01–02 |
| Book a room | Open from a selected offer. Review guest details, payment and the booking outcome. Without a selected offer, return to search. | UC-02, UC-03, US-03–04, US-06 |
| Manage booking | Retrieve an authorized reservation. Review payment status, preview cancellation terms or check refund status. | UC-03, UC-04, US-06, US-09–10 |
| Front desk | Reception opens daily arrivals or stay details. Booking details should expose email delivery failures if authorized. | UC-06–09, US-05 |
| Housekeeping | Open the cleaning queue and view the relevant room details. Direct access is pending Q05. | UC-10 |
| Finance | Review discrepancies and late payment exceptions under reconciliation. | UC-11, US-07–08 |
| Reports | Management selects revenue or occupancy by reporting period. | UC-12–13 |

## Cross-links and states

- Booking outcome links to reservation details. A pending payment links to payment status. Preserve the distinction between payment received and booking confirmed.
- Cancellation review shows the refund before commitment. After cancellation, a positive balance links to refund status. A zero balance shows that no refund is due.
- UC-05 is a provider interaction. Its customer-visible outcome belongs under refund status. The payment and email providers do not have guest menu entries.
- Sold out, lookup failed and price unavailable are separate states of search results. A failed lookup must not imply that the hotel has sold out.

## Questions for review

1. Can a guest retrieve a reservation without an account? Decide the verification method before specifying the lookup flow.
2. Can housekeeping access the queue directly, or does reception relay updates?
3. Should refund tracking be guest-visible? FR-020 covers submission only. Status visibility needs a separate decision.
4. Should IT monitoring remain external? The map omits an IT section pending Q08.

## Proposed tree test

Give each participant an authorized role and a task without showing the expected path. Record first choice, final destination, wrong turns and completion. These are unexecuted checks.

| Task | Expected destination |
|---|---|
| You paid yesterday but have no confirmation. Where can you check the payment? | Manage booking → Payment status |
| How much would you receive if you cancelled today? | Manage booking → Cancel & review refund |
| Which rooms need cleaning? | Housekeeping → Cleaning queue |
| Which refund differs from the provider record? | Finance → Refund differences |
| What percentage of eligible rooms was occupied yesterday? | Reports → Occupancy |

[Reference — Nielsen Norman Group, Information Architecture vs. Sitemaps](https://www.nngroup.com/articles/information-architecture-sitemaps/)
