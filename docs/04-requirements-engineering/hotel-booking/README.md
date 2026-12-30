# Hotel Booking System — Requirements Analysis

## 1. Overview

This case study applies requirements engineering techniques
to a hypothetical hotel booking system.

The exercise focuses on business analysis, functional
decomposition, requirements specification and validation.

All business figures, policies and stakeholder assessments
are educational assumptions.

## 2. Business Context

An independent hotel operates 50 rooms across three categories:

- Standard
- Deluxe
- Suite

Customers currently request reservations through telephone
and email.

Receptionists manually check availability, record reservations
in spreadsheets and send booking confirmations.

Management requires better visibility into reservations,
payments and room occupancy.

## 3. Problem Statement

The existing reservation process depends on manual data entry
and spreadsheet updates.

This creates risks of duplicate reservations, delayed
responses, inconsistent room availability and difficulty
reconciling payments.

The hotel seeks to improve reservation accuracy and reduce
manual administrative work.

## 4. Business Objectives

The following targets are proposed for stakeholder validation.

| ID | Objective | Target | Timeframe |
|---|---|---|---|
| BO-01 | Reduce booking processing time | 15 to 5 minutes | 6 months |
| BO-02 | Reduce duplicate reservations | Below 0.5% | 6 months |
| BO-03 | Increase online bookings | 60% of bookings | 12 months |
| BO-04 | Reduce manual data entry workload | 50% reduction | 6 months |
| BO-05 | Reduce report preparation time | 120 to 15 minutes | 3 months |

## 5. Current and Proposed Processes

| Area | AS-IS | TO-BE |
|---|---|---|
| Booking | Telephone and email | Online reservation |
| Availability | Spreadsheet lookup | Centralized availability |
| Reservation records | Manual entry | Automated recording |
| Conflict detection | Manual verification | Automated validation |
| Payment | Manual confirmation | Payment gateway integration |
| Notifications | Manual email | Automated confirmation |
| Reporting | Spreadsheet aggregation | Generated reports |

## 6. Project Scope

### In Scope

- Room availability search
- Customer information management
- Reservation management
- Online payment coordination
- Cancellation and refund processing
- Check-in and check-out
- Room status management
- Email notifications
- Revenue and occupancy reporting

### Out of Scope

- Restaurant management
- Human resource management
- Payroll
- Inventory management
- Customer loyalty programs
- Native mobile applications
- Multi-property management
- AI-based recommendations
- Full accounting functionality
- External booking marketplace integrations

## 7. System Boundary

The booking system manages reservations, availability,
business rules and transaction records.

External services provide payment processing and
email delivery.

The booking system remains responsible for tracking
integration outcomes and handling unsuccessful requests.

## 8. Initial Assumptions

- The hotel operates a single property.
- Room categories are predefined.
- The payment provider supports refunds.
- Customers can receive booking confirmations by email.
- The hotel maintains a defined cancellation policy.

These assumptions require validation.

## 9. Open Questions

- Can customers book multiple rooms in one reservation?
- Are guest bookings supported without registration?
- How long should an unpaid reservation remain active?
- Are deposits and partial payments supported?
- Which cancellation policies apply to each room category?
- How are taxes and additional fees calculated?
- What happens when a payment confirmation arrives late?
- Who can override room availability?
- How is room readiness confirmed after check-out?
- Which reports are required by management?

- Should the system prevent both duplicate booking requests and overbooking?
- Should operational monitoring be managed internally or by an external service?

## 10. Related Documents

### Requirements and verification

- [Functional requirements](requirements/functional-requirements.md) · [Quality targets](requirements/non-functional-requirements.md) · [Business rules](requirements/business-rules.md)
- [Use case diagram](use-cases.md) · [Detailed specifications](use-cases/)
- [User stories and Gherkin scenarios](user-stories/README.md)
- [Sitemap](information-architecture/README.md) · [Guest flows](user-flows/README.md)
- [Traceability matrix and open gaps](traceability-matrix.md)

### Analysis and diagrams

- [Stakeholder Analysis](stakeholders.md)
- [Functional Decomposition](functional-decomposition.md)
- [Functional Decomposition Diagram](diagrams/functional-decomposition.png)
- [Editable XMind Diagram](diagrams/functional-decomposition.xmind)

## Status

Draft — Educational case study.
