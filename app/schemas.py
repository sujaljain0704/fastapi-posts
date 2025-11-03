from pydantic import BaseModel,EmailStr,Field

from datetime import datetime
from typing import Optional,Annotated

class PostBase(BaseModel) :
  title : str
  content : str
  published : bool = True
  class config:
   from_attributes:True

class CreatePost(PostBase):
  pass

class AllPostResponse(PostBase):
  id : int
  created_at : datetime 
  owner_id:int
  pass

class UserCreateResponse(BaseModel):
  id:int
  name:str
  email:EmailStr 
  created_at:datetime
  class Config:
        from_attributes = True

class PostResponse(CreatePost):
 id : int
 created_at : datetime 
 owner_id:int
 owner:UserCreateResponse
 class Config:
        from_attributes = True

class UserCreate(BaseModel):
  name:str
  email:EmailStr
  password:str
          
class User_credentials(BaseModel):
  email:EmailStr
  password:str       


class Token(BaseModel):
   access_token : str 
   token_type :str

class TokenData(BaseModel):
   id : Optional[str] = None


class likeCreate(BaseModel):
   post_id:int
   dir: Annotated[int, Field(ge=0, le=1)]


class PostWithLikes(BaseModel):
    post: PostResponse
    total_likes: int 
    class config:
       from_attributes = True



