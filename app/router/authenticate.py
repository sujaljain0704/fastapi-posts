from fastapi import status,HTTPException,Depends,APIRouter
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import session
from .. import database,schemas,models,hashpwd
from ..OAuth import create_access_token

router = APIRouter(
    tags=["Authentication"]
)

@router.post("/login",status_code=status.HTTP_201_CREATED,response_model=schemas.Token)
def login(user_credentials:OAuth2PasswordRequestForm = Depends(),db:session = Depends(database.get_db)):
 user_data = db.query(models.User).filter(models.User.email == user_credentials.username).first()
 if user_data is None :
  raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="invalid credentials.")
 if not hashpwd.verify(user_credentials.password,user_data.password):
  raise HTTPException (status_code=status.HTTP_401_UNAUTHORIZED,detail="invalid credentials") 
 
 #token creation
 access_token = create_access_token(data = {"user_id":user_data.id})
 return {"access_token" : access_token,"token_type":"bearer"}