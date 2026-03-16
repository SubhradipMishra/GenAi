from functools import wraps

def authentication_system(func):

    @wraps(func)
    def middleware(*args, **kwargs):

        print(f"Calling {func.__name__}")
        print(f"[LOGS] Arguments are: {args}, {kwargs}")

        role = kwargs.get("role")

        if role not in ["user", "admin"]:
            print("Please login first!")
            return "No"

        elif role == "admin":
            print("Only admin access..")

        else:
            print("Only user access..")

        # call the actual function
        return func(*args, **kwargs)

    return middleware


@authentication_system
def checkAuthentication(*args, **kwargs):
    print("Authentication is checking......")


checkAuthentication(role="admin")
checkAuthentication(role="user")
checkAuthentication(role="student")