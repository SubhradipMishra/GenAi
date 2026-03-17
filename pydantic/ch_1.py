from pydantic import BaseModel


class UserProfile(BaseModel):
    name: str
    age: int
    email: str


user = UserProfile(
    name="Subhradip",
    age=21,
    email="mishrasubhradip2005@gmail.com"
)

print(user.model_dump())   # dict
print(user.model_dump_json())  # JSON
print(user)