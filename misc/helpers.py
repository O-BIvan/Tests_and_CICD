import datetime
import string
from random import choices,randint
import allure


def get_booking_data():
    booking = {
    "firstname": get_random_name(randint(1,10)),
    "lastname": get_random_name(randint(1, 15)),
    "totalprice": 150,
    "depositpaid": True,
    "bookingdates": get_checkin_checkout_dates(),
    "additionalneeds": "Breakfast",
    }
    return booking

def get_random_name(name_length=5):
    name = "".join(choices(string.ascii_lowercase, k=name_length)).capitalize()
    return name

def get_checkin_checkout_dates():
    today = datetime.date.today()
    date_checkin = (today + datetime.timedelta(days=randint(1,14)))
    date_checkout = (date_checkin + datetime.timedelta(days=randint(1,14)))
    return {
        "checkin": date_checkin.strftime("%Y-%m-%d"),
        "checkout": date_checkout.strftime("%Y-%m-%d")
    }

def allure_http_logger(func):
    def wrapper(method, url, **kwargs):
        response = func(method, url, **kwargs)
        allure.attach(
            f"{method} {url}",
            name="request",
            attachment_type=allure.attachment_type.TEXT
        )

        allure.attach(
            response.text,
            name=f"response {response.status_code}",
            attachment_type=allure.attachment_type.JSON
        )
        return response
    return wrapper