from faker import Faker

fake = Faker()

def create_valid_note_payload():

    return {
        "title": fake.sentence(nb_words=5),
        "content": fake.text(max_nb_chars=100)
    }

def create_invalid_note_payload():

    return {
        "title": "",
        "content": ""
    }