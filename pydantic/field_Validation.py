
from pydantic import BaseModel , field_validatior,model_validator


class UserModel(BaseModel):
    username:str

    @field_validatior('username')
    def username_length(cls,v):
        if(len(v)<4):
            raise ValueError("Username must be at least 4 characters")
        
         
class SignupForm(BaseModel):
    password:str
    confirm_password:str

    @model_validator(mode='after')
    def password_match(cls,values):
        if values.password != values.confirm_password:
            raise ValueError("Password do not match")
        return values