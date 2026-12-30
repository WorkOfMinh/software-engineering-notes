@UC-02
Feature: Reserve room

  @US-03 @AC-02-01
  Scenario: Confirm an eligible request
    Given one Deluxe room remains and all confirmation conditions are met
    When one eligible request is submitted
    Then exactly one reservation is confirmed

  @US-03 @AC-02-02
  Scenario: Protect the last room
    Given two distinct eligible requests compete for the last Deluxe room on identical dates
    When both requests are submitted concurrently
    Then at most one reservation is confirmed
    And any paid but unconfirmed request is flagged for review

  @US-04 @AC-02-03
  Scenario: Recover an accepted booking
    Given two rooms were available before request R1 was accepted and one payment was initiated
    When I replay R1 unchanged within the retry window
    Then exactly one reservation exists for R1
    And the payment provider has received only one payment request

  @US-04 @AC-02-04
  Scenario: Reject a changed replay
    Given request R1 was accepted for 10 to 12 May
    When I reuse R1 for 11 to 13 May within the retry window
    Then a reference conflict is reported
    And the original stay remains 10 to 12 May

  @US-05 @AC-02-05
  Scenario: Preserve confirmation after email rejection
    Given booking B1 is confirmed
    When the email provider rejects its confirmation email
    Then B1 remains confirmed
    And the failed submission is recorded against B1
