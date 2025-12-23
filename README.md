# Petstore API Automation Tests

This project contains API automation tests for the Pet endpoints
from https://petstore.swagger.io using Python, pytest, and requests.

## Endpoints Covered (7)
1. POST /pet
2. PUT /pet
3. GET /pet/{petId}
4. DELETE /pet/{petId}
5. GET /pet/findByStatus
6. GET /pet/findByTags (Deprecated)
7. POST /pet/{petId}/uploadImage

## Test Coverage
- CRUD operations
- Positive and negative scenarios
- Search by status and tags
- Image upload validation

## Prerequisites
- Python 3.8+
- pip

## Setup
```bash
pip install -r requirements.txt
```

## Run Tests
```bash
pytest -v
```

## Run Tests with logs
```bash
pytest -v --log-cli-level=INFO
```
