@UC-04
Feature: Cancel reservation

  @US-09 @AC-04-01
  Scenario: Preview without committing
    Given an eligible active booking has 200 USD collected, 40 USD refunded and a 30 USD fee
    When I request a cancellation preview
    Then the preview shows 130 USD refundable
    And the booking remains active
    And no refund request is sent

  @US-10 @AC-04-02
  Scenario: Submit a positive refund
    Given an eligible booking has an unchanged approved refund of 130 USD
    When I confirm cancellation
    And the refund handoff runs
    Then the cancellation records 130 USD due
    And the provider receives one refund request for 130 USD

  @US-10 @AC-04-03
  Scenario: Cancel without a refund
    Given an eligible booking has 100 USD collected, 80 USD refunded and a 30 USD fee
    When I confirm the zero-refund preview
    Then the booking is cancelled
    And no refund request is sent

  @US-10 @AC-04-04
  Scenario: Repeat cancellation safely
    Given one cancellation and one refund obligation were saved for B1
    When I repeat the cancellation confirmation
    Then B1 has one cancellation and one refund obligation

  @US-09 @AC-04-05
  Scenario: Reconfirm changed terms
    Given the proposed reapproval policy applies and a 130 USD preview has expired
    When I confirm the old preview after the refund falls to 110 USD
    Then a new preview shows 110 USD
    And the booking remains active pending a fresh decision
