Feature: Update a note

Scenario: Successfully update a note with valid ID
  Given a note exists with a known ID
  When I update the note's information
  Then the server responds with success (HTTP 200)
  And the note has been successfully updated

Scenario: Fail to update a note with invalid ID
  Given an invalid note ID
  When I try to update the note's information
  Then the server responds with failure (HTTP 404)
