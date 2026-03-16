from functools import wraps

def logger(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Calling function: {func.__name__}") # dunder
        print(f"[LOG] Arguments: args={args}, kwargs={kwargs}")

        result = func(*args, **kwargs)

        print(f"[LOG] Function {func.__name__} executed successfully")
        return result

    return wrapper


@logger
def call_logger(*args, **kwargs):
    print(f"User name is {kwargs.get('name')} and his age is {args[0]}" )
    return "done"

print(f"Name{call_logger.__name__}")


call_logger(10, name="Subhradip")