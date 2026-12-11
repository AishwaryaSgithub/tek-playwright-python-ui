
import os

BASE_URL = os.getenv(
    "BASE_URL",
    "https://www.saucedemo.com/"
)

USERNAME = os.getenv(
    "SAUCE_USERNAME",
    "standard_user"
)

PASSWORD = os.getenv(
    "SAUCE_PASSWORD",
    "secret_sauce"
)
