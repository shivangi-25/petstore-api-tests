# Base configuration
BASE_URL = "https://petstore.swagger.io/v2"
PET_ENDPOINT = f"{BASE_URL}/pet"

# Test Pet IDs
VALID_PET_ID = 123456789
INVALID_PET_ID = 00000000

# Payloads
CREATE_PET_PAYLOAD = {
    "id": VALID_PET_ID,
    "name": "Bingo",
    "status": "available"
}

UPDATE_PET_PAYLOAD = {
    "id": VALID_PET_ID,
    "name": "BingoUpdated",
    "status": "sold"
}

INVALID_PET_PAYLOAD = {
    "name": 123
}

# Search data
VALID_STATUS = "available"
INVALID_STATUS = "invalid_status"
TAGS = "dog"