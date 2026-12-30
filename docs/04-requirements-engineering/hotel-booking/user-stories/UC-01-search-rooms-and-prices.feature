@UC-01
Feature: Search rooms and prices

  @US-02 @AC-01-01
  Scenario: Quote two nights
    Given Deluxe is available for 10 and 11 May at 100 and 120 USD with no extras
    When I search for one guest from 10 to 12 May
    Then the Deluxe total is 220 USD

  @US-01 @AC-01-02
  Scenario: Reject a zero-night stay
    Given only overnight stays are allowed
    When I search with arrival and departure on 10 May
    Then the search is rejected for invalid dates

  @US-01 @AC-01-03
  Scenario: Exclude a partially sold-out category
    Given Deluxe is available on 10 May but sold out on 11 May
    When I search for one guest from 10 to 12 May
    Then Deluxe is absent from the results

  @US-01 @AC-01-04
  Scenario: Allow adjacent stays
    Given the only Deluxe room is vacated on 10 May and available for the following two nights
    When I search for one guest from 10 to 12 May
    Then Deluxe appears in the results

  @US-01 @AC-01-05
  Scenario: Respect room capacity
    Given only rooms for two are available
    When I search for one room for three guests
    Then no category qualifies
