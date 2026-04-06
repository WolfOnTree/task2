from datetime import datetime
from pydantic import BaseModel, Field, EmailStr, model_validator, field_validator, ValidationError

class UserRegistration(BaseModel):
    username: str = Field(min_length=3, max_length=20, pattern=r'^[a-zA-Z0-9_]+$')
    email: EmailStr
    password: str = Field(min_length=8)
    password_confirm: str = Field(exclude=True)
    age: int = Field(ge = 18, le = 120)
    registration_date: datetime = Field(default_factory=datetime.now)
    real_name: str = Field(min_length=2)
    phone_number: str= Field(pattern=r'^\+\d-\d{3}-\d{2}-\d{2}$')


    @field_validator("password")
    def validate_password(cls, value: str):
        if not any(ch.isdigit() for ch in value):
            raise ValueError("Пароль должен содержать хотя бы одну цифру")
        if not any(ch.isupper() for ch in value):
            raise ValueError("Пароль должен содержать хотя бы одну заглавную букву")
        if not any(ch.islower() for ch in value):
            raise ValueError("Пароль должен содержать хотя бы одну строчную букву")
        return value

    @model_validator(mode = "after")
    def validate_password_confirm(self):
        if self.password == self.password_confirm:
            return self
        else:
            raise ValueError("Пароли не совпадают")
        
    @field_validator("real_name")
    def validate_real_name(cls, value: str):
        if not value[0].isupper():
            raise ValueError("Реальное имя должно начинаться с заглавной буквы")
        else:
            return value
        
def register_user(data: dict):
    try:
        user = UserRegistration(**data)
        return user
    except ValidationError as e:
        return e.errors()