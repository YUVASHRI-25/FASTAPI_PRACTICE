from pydantic import BaseModel, EmailStr, Field, field_validator,json


class User(BaseModel):
    name:str
    email:str
    account_id:int

    @field_validator("account_id")
    def validate_account_id(cls, v):
        if v <= 0:
            raise ValueError("Account ID must be a positive integer")
        return v


user=User(name="John",email="john@gmail.com",account_id=123)
print(user.name)

user_json=user.json()
print(user_json)

user_json_obj=user.dict
print(user_json_obj)

json_str='{"name":"John","email":"john@gmail.com","account_id":123}'
user=User.parse_raw(json_str)
print(user)