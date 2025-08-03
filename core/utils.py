from apps.auth.models import codes_query
from apps.auth.views import RegisterView, LoginView
from core.database import execute_query

main_menu = """
1. Show products
2. Register
3. Login
4. Exit
"""


def get_user_option(menu: str, max_option: int):
    print(menu)
    option = input("Enter your option: ")
    if not (1 <= int(option) <= max_option):
        print("Invalid option number!")
        get_user_option(menu, max_option)
    elif option == "2":
        register_view = RegisterView()
        if register_view.register():
            print("Successfully registered!!!")
        else:
            print("Something went wrong")
    elif option == "3":
        login_view = LoginView()
        result = login_view.login()
        if result == "user":
            print("Welcome to user menu")
        elif result == "admin":
            pass
        else:
            print("Something went wrong!!")
    elif option == '4':
        print("Good Bye!!!")
        return None
    return get_user_option(menu, max_option)


def execute_tables():
    from apps.auth.models import users_query
    from apps.chat.models import messages_query
    from apps.posts.models import posts_query, comments_query

    execute_query(query=users_query)
    execute_query(query=messages_query)
    execute_query(query=posts_query)
    execute_query(query=comments_query)
    execute_query(query=codes_query)