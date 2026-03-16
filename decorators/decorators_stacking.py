def logger(func):
    def wrapper(*args, **kwargs):
        print("Logging...")
        return func(*args, **kwargs)
    return wrapper


def timer(func):
    def wrapper(*args, **kwargs):
        print("Timer start")
        return func(*args, **kwargs)
    return wrapper


@logger
@timer
def run():
    print("Running function")

run()