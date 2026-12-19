"""Modul User: model pengguna dengan validasi data."""

import re

EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


class User:
    """Representasi pengguna dengan nama, email, dan umur yang valid."""

    def __init__(self, name, email, age):
        if not name or name.strip() == "":
            raise ValueError("Name required")
        if not email or not EMAIL_PATTERN.match(email):
            raise ValueError("Invalid email")
        if age < 0 or age > 150:
            raise ValueError("Invalid age")
        self.name = name
        self.email = email
        self.age = age

    def get_name(self):
        return self.name

    def get_email(self):
        return self.email

    def get_age(self):
        return self.age
