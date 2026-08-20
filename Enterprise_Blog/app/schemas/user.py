from datetime import datetime
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: str
    email: EmailStr
    role: str
    created_at: datetime
    updated_at: datetime

    class config:
        from_attributes = True

class TokenResponse(BaseModel):
    access_token = str
    token_type = str = 'bearer'
    user_id = int
    email: EmailStr
    role: str