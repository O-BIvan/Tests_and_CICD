import pytest
from misc.helpers import get_booking_data

TIMEOUT = (10, 30) # Heroku default timeout = 30 sec

@pytest.mark.smoke
def test_ping(session, get_base_url):
    response = session.get(f"{get_base_url}/ping", timeout=TIMEOUT)
    assert response.status_code == 201, f"Expected status code is 201, got: {response.status_code}"

@pytest.mark.smoke
def test_booking(session, get_base_url):
    booking_data = get_booking_data()
    response = session.post(f"{get_base_url}/booking", json=booking_data, timeout=TIMEOUT)
    assert response.status_code == 200, f"Expected status code is 200, got: {response.status_code}"
    assert response.json()["bookingid"] > 0
    assert response.json()["booking"]["lastname"] == booking_data["lastname"], (f"Lastname does not match, "
                                                                     f"response: {response.json()["lastname"]}, "
                                                                     f"booking: {booking_data["lastname"]}")

def test_get_booking(session, get_base_url):
    booking_data = get_booking_data()
    created_booking = session.post(f"{get_base_url}/booking", json=booking_data, timeout=TIMEOUT).json()
    response = session.get(f"{get_base_url}/booking/{created_booking["bookingid"]}")
    assert response.status_code == 200, f"Expected status code is 200, got: {response.status_code}"
    assert response.json()["lastname"]  == booking_data["lastname"], (f"Lastname does not match, "
                                                                     f"response: {response.json()["lastname"]}, "
                                                                     f"booking: {booking_data["lastname"]}")

def test_auth_incorrect_credentials(session, get_base_url):
    response = session.post(f"{get_base_url}/auth", timeout=TIMEOUT)
    assert response.status_code == 200, f"Expected status code is 200, got: {response.status_code}"
    assert response.json().get("token") is None, f"Token field is present, got: {response.json().values()}"
