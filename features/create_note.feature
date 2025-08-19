Feature: Create a note

Scenario: Successfully create a note
  Given I have a valid note payload
  When I submit this note for creation
  Then the server responds with success (HTTP 200)
  And the created note contains the expected fields

Scenario: Unsuccessfully create a note with invalid data
  Given I have an invalid note payload
  When I try to submit this note for creation
  Then the server responds with failure (HTTP 400)