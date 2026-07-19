from pydantic import EmailStr,BaseModel
from datetime import datetime

class PostBase(BaseModel):
    title:str
    description:str
    published:bool=True

class PostCreate(PostBase):
    owner_id:int

class Post(PostBase):
    id:int
    created_at:datetime
    owner_id:int

    class Config:
        orm_mode=True

class UserCreate(BaseModel):
    email:EmailStr
    password:str

class UserOut(BaseModel):
    id:int
    email:EmailStr
    created_at:datetime

    class Config:
        orm_mode=True