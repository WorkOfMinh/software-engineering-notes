# Hotel Booking System — Use case overview

[Case study](README.md) · [Editable diagram](diagrams/use-case-diagram.drawio) · [Requirements](requirements/functional-requirements.md) · [Rules](requirements/business-rules.md)

![Seven external roles and thirteen hotel booking use cases](diagrams/use-case-diagram.png)

The lines show participation. The vertical order does not prescribe a workflow. Green groups booking activities, blue groups hotel operations and purple groups financial and management reviews.

| ID | Goal | Participating roles | Coverage and gaps |
|---|---|---|---|
| UC-01 | Search rooms and prices | Customer | FR-003–005. A quote does not guarantee capacity. |
| UC-02 | Reserve a room | Customer, Email Provider | FR-001, FR-002, FR-006, FR-008, FR-009, FR-018, FR-019. The provider participates in the confirmation path only. |
| UC-03 | Pay for a booking | Customer, Payment Provider | FR-007. Confirmation timing remains open under Q03. |
| UC-04 | Cancel a reservation | Customer | FR-010 covers the preview. The cancellation state change still needs a requirement. |
| UC-05 | Request a refund from provider | Payment Provider | FR-020. The hotel system initiates this interaction after confirmed cancellation with a positive approved refund. The provider is a supporting actor. |
| UC-06 | View daily arrivals | Receptionist | FR-011 |
| UC-07 | Check in a guest | Receptionist | Scope §6. Specify successful check-in and decide on BR-010 under Q05. |
| UC-08 | Check out a guest | Receptionist | Scope §6. Define the departure record and the room state immediately after checkout. |
| UC-09 | Update room status | Receptionist | FR-012. Authority to mark a room ready remains open. |
| UC-10 | View cleaning queue | Housekeeping Staff | FR-013, NFR-006. Direct access is a draft assumption. |
| UC-11 | Reconcile payments and refunds | Finance Staff | FR-016 covers amount differences. Missing records are still open. |
| UC-12 | Review revenue | Hotel Manager | FR-014, D04 |
| UC-13 | Review occupancy | Hotel Manager | FR-015, BR-011, BR-012 |

## Review decisions

- STK-05 remains a stakeholder. Add the IT Administrator as an actor if Q08 assigns incident review to this system.
- STK-06 and STK-07 represent external services in this view. Their connections do not imply staff access.
- UC-04 and UC-05 have different outcomes. A cancellation with a zero refundable balance can complete without a payment-provider request. Confirm whether refunds always occur during cancellation or can be handled later before adding an extension relationship.
- UC-07 and UC-08 are in scope even though their core functional requirements are still missing.

[UML reference — IBM, Creating use-case diagrams](https://www.ibm.com/docs/en/rational-soft-arch/10.0.0?topic=diagrams-creating-use-case)
