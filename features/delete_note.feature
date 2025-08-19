Feature: Delete a note

Scenario: Successfully delete a note with valid ID
  Given a note exists with a known ID
  When I delete the note by its ID
  Then the server responds with success (HTTP 200)
  And the note does not exist anymore

Scenario: Fail to delete a note with invalid ID
  Given an invalid note ID
  When I try to delete the note by its ID
  Then the server responds with failure (HTTP 404)