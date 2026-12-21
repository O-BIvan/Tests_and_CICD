import os
import pytest
import requests



@pytest.fixture(scope="session")
def get_base_url():
    return os.getenv("BASE_URL", "https://restful-booker.herokuapp.com")

def get_api_admin_creds():
    return os.getenv("TEST_API_ADMIN_CREDS")

@pytest.fixture(scope="session")
def session():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
    return s