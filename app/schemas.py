from pydantic import EmailStr,BaseModel
from datetime import datetime

class PostBase(BaseModel):
    title:str
    description:str
    published:bool=True

class PostCreate(PostBase):
    pass

class Post(PostBase):
    id:int
    created_at:datetime