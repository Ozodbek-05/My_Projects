from twilio.rest import Client
from apps.auth.utils import get_random_code
from core.database import execute_query
from core.config import account_sid, auth_token


class RegisterView:
    def send_code(self, phone_number: str, code: str) -> None:
        twilio_number = '+17752699800'
        to_number = phone_number
        try:
            client = Client(account_sid, auth_token)
            message = client.messages.create(
                body=f"Hello! This is your Olx_n68 account verification code: {code}",
                from_=twilio_number,
                to=to_number
            )
            print("Please check your messages and enter the 6-digit")
        except Exception as e:
            print(f"Something went wrong!!: {e}")

    def check_code(self):
        user_code = input("Code: ")
        query = """SELECT sms_code FROM codes WHERE sms_code = %s;"""
        params = (user_code, )
        code = execute_query(query=query, params=params, fetch="one")
        if not code:
            print("Invalid code!!")
            return self.check_code()
        else:
            query_number = """SELECT phone_number FROM codes WHERE sms_code = %s;"""
            params = (user_code, )
            phone_number = execute_query(query=query_number, params=params, fetch="one")

            update_query = """UPDATE users SET is_active = true WHERE phone_number = %s;"""
            params = (phone_number[0],)
            execute_query(query=update_query, params=params)
            return True


    def register(self):
        full_name = input("Enter your full name: ")
        p_number = input("Enter phone_number: ")
        query = """SELECT phone_number FROM users WHERE phone_number = %s;"""
        params = (p_number, )
        phone_number = execute_query(query=query, params=params, fetch="one")
        if phone_number:
            print("This account is already registered. Enter another phone number!!")
            return self.register()
        else:
            password1 = input("Enter a new password: ")
            password2 = input("Confirm your password again: ")

        while password1 != password2:
            print("Doesnt not match")
            password1 = input("Enter your password: ")
            password2 = input("Confirm your password: ")
        query = """INSERT INTO users (full_name, phone_number, password) values (%s, %s, %s);"""
        params = (full_name, p_number, password1,)
        execute_query(query=query, params=params)
        random_code = get_random_code(phone_number=p_number)
        self.send_code(phone_number=p_number, code=random_code)
        return self.check_code()


class LoginView:
    def login(self):
        counter = 1
        while counter <= 3:
            phone_number = input("Enter your phone number: ")
            password = input("Enter your password: ")
            # if email == admin_email and password == admin_password:
            #     return "admin"
            query = """SELECT phone_number FROM users WHERE phone_number = %s and password = %s;"""
            params = (phone_number, password,)
            user = execute_query(query=query, params=params, fetch="one")
            if user:
                update_query = """UPDATE users SET is_login = true WHERE phone_number = %s;"""
                params = (user[0],)
                execute_query(query=update_query, params=params)
                return "user"
            else:
                print("Invalid username or password")
            counter += 1
        print("Too many failed attempts. Access denied.")
        return False


class Logout:
    def logout():
        update_query = """UPDATE users SET is_login = false;"""
        execute_query(query=update_query)