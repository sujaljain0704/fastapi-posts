from jose import JWTError,jwt 
from datetime import datetime,timedelta
from . import schemas,database,models
from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from .configed import settings


oauth_scheme = OAuth2PasswordBearer(tokenUrl="login")
#secretKey
SECRET_KEY = settings.secret_key
#algorithm
ALGORITHM = settings.algorithm
#epiration time
ACCESS_TOKEN_EXPIRE_TIME = settings.ACCESS_TOKEN_EXPIRE_TIME



def create_access_token(data:dict):
    to_encode=data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_TIME)
    to_encode.update({"exp":expire})

    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
  
    return encoded_jwt

def verify_access_token(token : str,credentials_exception):
    try:
      payload = jwt.decode(token,SECRET_KEY,algorithms=ALGORITHM)
      id= payload.get("user_id")
     
      if id is None:
          raise credentials_exception 
      token_data = schemas.TokenData(id = str(id) )
      return token_data                                            

    except JWTError :
        raise credentials_exception
    
def get_current_user(token:str = Depends(oauth_scheme),db: Session = Depends(database.get_db)):
    credentials_exception =HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="could not validate credentials or token has been expired.",headers={"WWW-authenticate":"bearer"})
    current_token = verify_access_token(token,credentials_exception)
    logined_user = db.query(models.User).filter(models.User.id == int(current_token.id)).first()
    return logined_user      