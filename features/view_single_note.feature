Feature: View single note

Scenario: Retrieve a note using a valid ID
  Given a note exists with a known ID
  When I retrieve the note by its ID
  Then the server returns the corresponding note details

Scenario: Attempting to retrieve a note using an invalid ID
  Given an invalid note ID
  When I try to retrieve the note by its ID
  Then the server responds with not found (HTTP 404)