import os
import pytest
import requests

from misc.helpers import get_booking_data, allure_http_logger

@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", "https://restful-booker.herokuapp.com")

@pytest.fixture(scope="session")
def admin_credentials():
    return {
        "username": os.getenv("API_USERNAME", "admin"),
        "password": os.getenv("API_PASSWORD", "password123"),
    }

@pytest.fixture(scope="session")
def timeout():
    return (
        int(os.getenv("TIMEOUT_CONNECT", "10")),
        int(os.getenv("TIMEOUT_READ", "30"))
    )

@pytest.fixture(scope="function")
def auth_token(admin_credentials, base_url, timeout):
    response = requests.post(f"{base_url}/auth", json=admin_credentials,
                             timeout=timeout)
    assert response.status_code == 200, f"Failed to auth with code {response.status_code}"
    return response.json()["token"]

@pytest.fixture(scope="session")
def session():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
    source = s.request
    s.request = allure_http_logger(source)
    return s

@pytest.fixture(scope="function")
def auth_session(auth_token):
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json", "Accept": "application/json", "Cookie": f"token={auth_token}"})
    source = s.request
    s.request = allure_http_logger(source)
    return s

@pytest.fixture(scope="function")
def created_booking(session, base_url, timeout):
    booking_data = get_booking_data()
    response = session.post(f"{base_url}/booking", json=booking_data, timeout=timeout)
    assert response.status_code == 200, f"Expected status code is 200, got: {response.status_code}"
    return response
