from behave import given, when, then
from pages.api_client import APIClient
from factories.note_factory import create_valid_note_payload, create_invalid_note_payload
client = APIClient()

@given("I have a valid note payload")
def step_i_have_a_valid_note_payload(context):
    context.note_payload = create_valid_note_payload()

@given("I have an invalid note payload")
def step_i_have_an_invalid_note_payload(context):
    context.note_payload = create_invalid_note_payload()

@when("I submit this note for creation")
def step_i_submit_this_note_for_creation(context):
    context.response = client.create_note(context.note_payload)

@when("I try to submit this note for creation")
def step_i_try_to_submit_this_note_for_creation(context):
    context.response = client.create_note(context.note_payload)

@then("the server responds with success (HTTP {expected_status:d})")
def step_server_responds_with_success(context, expected_status):
    assert context.response.status_code == expected_status, \
        f"Expected status {expected_status}, but got {context.response.status_code}"

@then("the created note contains the expected fields")
def step_the_created_note_contains_the_expected_fields(context):
    response_json = context.response.json()
    assert response_json["title"] == context.note_payload["title"]
    assert response_json["content"] == context.note_payload["content"]