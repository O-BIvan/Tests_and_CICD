import copy
import pytest
from misc.helpers import get_booking_data


@pytest.mark.smoke
def test_ping(session, base_url, timeout):
    response = session.get(f"{base_url}/ping", timeout=timeout)
    assert response.status_code == 201, f"Expected status code is 201, got: {response.status_code}"

@pytest.mark.smoke
def test_booking(session, base_url, timeout):
    booking_data = get_booking_data()
    response = session.post(f"{base_url}/booking", json=booking_data, timeout=timeout)
    assert response.status_code == 200, f"Expected status code is 200, got: {response.status_code}"
    assert response.json()["bookingid"] > 0
    assert response.json()["booking"]["lastname"] == booking_data["lastname"], (f"Lastname does not match, "
                                                                     f"response: {response.json()["lastname"]}, "
                                                                     f"booking: {booking_data["lastname"]}")

def test_get_booking(session, base_url, timeout):
    booking_data = get_booking_data()
    created_booking = session.post(f"{base_url}/booking", json=booking_data, timeout=timeout).json()
    response = session.get(f"{base_url}/booking/{created_booking["bookingid"]}")
    assert response.status_code == 200, f"Expected status code is 200, got: {response.status_code}"
    assert response.json()["lastname"]  == booking_data["lastname"], (f"Lastname does not match, "
                                                                     f"response: {response.json()["lastname"]}, "
                                                                     f"booking: {booking_data["lastname"]}")

def test_auth_correct_credentials(session, base_url, timeout, admin_credentials):
    response = session.post(f"{base_url}/auth", json=admin_credentials, timeout=timeout)
    assert response.status_code == 200, f"Expected status code is 200, got: {response.status_code}"
    assert response.json().get("token") is not None, f"Token field is not present, got: {response.json().values()}"

def test_update_booking(auth_session, base_url, timeout, created_booking):
    booking_data = get_booking_data()
    updated_booking_data = copy.deepcopy(booking_data)

    NEW_LASTNAME = "CHANGED LASTNAME"
    NEW_NEEDS = "Dinner"
    updated_booking_data["lastname"] = NEW_LASTNAME
    updated_booking_data["additionalneeds"] = NEW_NEEDS

    assert booking_data["lastname"] != updated_booking_data["lastname"]
    assert booking_data["additionalneeds"] != updated_booking_data["additionalneeds"]

    new_booking = created_booking
    booking_id = new_booking.json()["bookingid"]
    assert created_booking.status_code == 200, f"Booking creation failed with code: {created_booking.status_code}"

    update = auth_session.put(f"{base_url}/booking/{booking_id}", json=updated_booking_data,
                              timeout=timeout)
    assert update.status_code == 200, f"Update failed with code: {update.status_code}"

    updated_booking = auth_session.get(f"{base_url}/booking/{booking_id}", timeout=timeout)
    assert updated_booking.status_code == 200, f"Getting updated data failed with code: {updated_booking.status_code}"

    saved_booking = updated_booking.json()
    assert saved_booking["lastname"] == NEW_LASTNAME
    assert saved_booking["additionalneeds"] == NEW_NEEDS
    assert saved_booking["firstname"] == booking_data["firstname"]
    assert saved_booking["totalprice"] == booking_data["totalprice"]
    assert saved_booking["depositpaid"] == booking_data["depositpaid"]
    assert saved_booking["bookingdates"] == booking_data["bookingdates"]

def test_auth_correct_credentials_broken(session, base_url, timeout, admin_credentials):
    session.post(f"{base_url}/auth", json=admin_credentials, timeout=timeout)
    assert 1 == 0 , f"This test is broken SADGE"

