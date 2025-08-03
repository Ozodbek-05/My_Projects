import random
from core.database import execute_query


def get_random_code(phone_number):
    random_code = random.randint(100000, 999999)
    try:
        query = """SELECT sms_code FROM codes;"""
        codes = execute_query(query=query, fetch="all")
        for code in codes:
            if code == str(random_code):
                get_random_code(phone_number=phone_number)
        query = """INSERT INTO codes (phone_number, sms_code) values (%s, %s);"""
        params = (phone_number, str(random_code))
        execute_query(query, params)
        return str(random_code)
    except Exception as e:
        return f"Something went wrong {e}"