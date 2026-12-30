@UC-03
Feature: Pay for booking

  @US-07 @AC-03-01
  Scenario: Credit a matching payment
    Given B1 owes 220 USD under attempt P1
    When the provider confirms 220 USD for B1 and P1
    Then one payment of 220 USD is credited to B1
    And B1 proceeds to reservation eligibility review

  @US-06 @AC-03-02
  Scenario: Handle timeout
    Given one payment request has been sent for B1
    When the provider response times out
    Then B1 shows a pending payment
    And the provider has received only one payment request

  @US-06 @AC-03-03
  Scenario: Resist a second click
    Given one submitted payment for B1 is pending
    When I press Pay again before resolution
    Then the provider has received only one payment request

  @US-07 @AC-03-04
  Scenario: Ignore repeated success
    Given P1 has already credited 220 USD to B1
    When the same success notification for P1 arrives again
    Then B1 remains credited exactly once for 220 USD

  @US-07 @AC-03-05
  Scenario: Flag a discrepancy
    Given B1 owes 220 USD
    When the provider reports 210 USD for the matching attempt
    Then a mismatch is flagged
    And B1 is not marked paid

  @US-08 @AC-03-06
  Scenario: Review late payment
    Given B1 expired while its payment was pending
    When a matching success arrives after expiry
    Then the payment is recorded for review
    And B1 remains expired
