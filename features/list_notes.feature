Feature: List all notes

Scenario: Get all notes when there are no notes
  Given there are no existing notes
  When I request all notes
  Then the server returns an empty list of notes

Scenario: Get all notes when there are some notes
  Given there are some existing notes
  When I request all notes
  Then the server returns a non-empty list of notes