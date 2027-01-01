
from datetime import datetime, date
import re


class DataValidator:

    @staticmethod
    def is_null(val):
        if val is None or val == '':
            return True
        else:
            return False

    @staticmethod
    def is_not_null(val):
        if val is None or val == "":
            return False
        else:
            return True

    @staticmethod
    def is_alphabet(val):
        if isinstance(val, str) and re.fullmatch(r"[A-Za-z]+(?:\s+[A-Za-z]+)*", val.strip()):
            return True
        else:
            return False

    @staticmethod
    def is_email(val):
        if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", val):
            return True
        else:
            return False

    @staticmethod
    def is_password(val):
        if re.fullmatch(r"(?=.*[A-Za-z])(?=.*\d)(?=.*[^A-Za-z0-9\s])\S{8,}", val):
            return True
        else:
            return False

    @staticmethod
    def is_dob(val):
        try:
            dob = datetime.strptime(val, "%Y-%m-%d").date()
            today = date.today()
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            return age >= 18
        except (TypeError, ValueError):
            return False

    @staticmethod
    def is_check(val):
        if val is None or val == "":
            return False
        try:
            return 0 <= int(val) <= 100
        except (TypeError, ValueError):
            return False

    @staticmethod
    def is_roll(val):
        if val is not None and re.fullmatch(r"\d+", str(val).strip()):
            return True
        else:
            return False

    @staticmethod
    def is_mobile(val):
        if val is not None and re.fullmatch(r"[6-9]\d{9}", str(val)) is not None:
            return True
        else:
            return False

    @staticmethod
    def is_phone(val):
        if val is not None and re.fullmatch(
                r"(?:(?:\+|0{0,2})91[\s-]?)?0?[6-9]\d{9}", str(val)
        ):
            return True
        else:
            return False
