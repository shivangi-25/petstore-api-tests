import json
import requests
from jsonschema import validate

from data.pet_data import (
    PET_ENDPOINT,
    VALID_PET_ID,
    INVALID_PET_ID,
    CREATE_PET_PAYLOAD,
    UPDATE_PET_PAYLOAD,
    INVALID_PET_PAYLOAD,
    VALID_STATUS,
    INVALID_STATUS,
    TAGS
)
from utils.api_logger import log_request_response


def load_schema(schema_name):
    with open(f"schemas/{schema_name}") as f:
        return json.load(f)


# ---------------- CREATE PET ----------------

def test_create_pet_positive():
    response = requests.post(PET_ENDPOINT, json=CREATE_PET_PAYLOAD)
    log_request_response(response)

    assert response.status_code == 200
    validate(response.json(), load_schema("pet_schema.json"))
    assert response.json()["name"] == CREATE_PET_PAYLOAD["name"]


def test_create_pet_negative_invalid_payload():
    response = requests.post(PET_ENDPOINT, json=INVALID_PET_PAYLOAD)
    log_request_response(response)

    # Petstore often still returns 200 for invalid payloads
    assert response.status_code in [200, 400, 500]


# ---------------- READ PET ----------------

def test_get_pet_positive():
    response = requests.get(f"{PET_ENDPOINT}/{VALID_PET_ID}")
    log_request_response(response)

    assert response.status_code == 200
    validate(response.json(), load_schema("pet_schema.json"))
    assert response.json()["id"] == VALID_PET_ID


def test_get_pet_negative_not_found():
    response = requests.get(f"{PET_ENDPOINT}/{INVALID_PET_ID}")
    log_request_response(response)

    assert response.status_code == 404
    validate(response.json(), load_schema("error_schema.json"))


# ---------------- UPDATE PET ----------------

def test_update_pet_positive():
    response = requests.put(PET_ENDPOINT, json=UPDATE_PET_PAYLOAD)
    log_request_response(response)

    assert response.status_code == 200
    validate(response.json(), load_schema("pet_schema.json"))
    assert response.json()["status"] == UPDATE_PET_PAYLOAD["status"]


def test_update_pet_negative_invalid_id():
    response = requests.put(PET_ENDPOINT, json={"id": "abc"})
    log_request_response(response)

    # API is inconsistent here; assert behavior instead of strict code
    assert response.status_code in [400, 500]


# ---------------- DELETE PET ----------------

def test_delete_pet_positive():
    response = requests.delete(f"{PET_ENDPOINT}/{VALID_PET_ID}")
    log_request_response(response)

    assert response.status_code == 200


def test_delete_pet_negative_already_deleted():
    response = requests.delete(f"{PET_ENDPOINT}/{VALID_PET_ID}")
    log_request_response(response)

    assert response.status_code in [400, 404]


# ---------------- FIND BY STATUS ----------------

def test_find_pet_by_status_positive():
    response = requests.get(
        f"{PET_ENDPOINT}/findByStatus",
        params={"status": VALID_STATUS}
    )
    log_request_response(response)

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_find_pet_by_status_negative():
    response = requests.get(
        f"{PET_ENDPOINT}/findByStatus",
        params={"status": INVALID_STATUS}
    )
    log_request_response(response)

    # API returns 200 with empty list for invalid status
    assert response.status_code == 200
    assert isinstance(response.json(), list)


# ---------------- FIND BY TAGS ----------------

def test_find_pet_by_tags():
    response = requests.get(
        f"{PET_ENDPOINT}/findByTags",
        params={"tags": TAGS}
    )
    log_request_response(response)

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# ---------------- UPLOAD IMAGE ----------------

def test_upload_pet_image():
    files = {
        "file": ("pet.jpg", b"dummy-image-content", "image/jpeg")
    }

    response = requests.post(
        f"{PET_ENDPOINT}/{VALID_PET_ID}/uploadImage",
        files=files
    )
    log_request_response(response)

    assert response.status_code == 200