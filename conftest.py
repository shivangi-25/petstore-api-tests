import pytest

BASE_URL = "https://petstore.swagger.io/v2"


@pytest.fixture(scope="session")
def base_url():
    """
    Provides the base URL for Petstore API tests.
    """
    return BASE_URL


@pytest.fixture
def headers():
    """
    Default headers for API requests.
    """
    return {
        "Content-Type": "application/json"
    }