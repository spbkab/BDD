import requests

class APIClient:
    BASE_URL = "http://localhost:5000/api/"

    def create_note(self, note_payload):

        return requests.post(self.BASE_URL + "notes", json=note_payload)

    def get_all_notes(self):

        return requests.get(self.BASE_URL + "notes")

    def get_note_by_id(self, note_id):

        return requests.get(self.BASE_URL + f"notes/{note_id}")

    def update_note(self, note_id, updated_data):

        return requests.put(self.BASE_URL + f"notes/{note_id}", json=updated_data)

    def delete_note(self, note_id):

        return requests.delete(self.BASE_URL + f"notes/{note_id}")