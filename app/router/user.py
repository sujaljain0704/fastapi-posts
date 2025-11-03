from fastapi import Response,status,HTTPException,Depends,APIRouter
from .. import schemas,models,hashpwd
from typing import List
from  sqlalchemy.orm import Session
from ..database import get_db

router = APIRouter(
   prefix="/user",
   tags=["Users"]
)

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.UserCreateResponse)
def create_user(user:schemas.UserCreate,db: Session = Depends(get_db)): 
      
      user.password= hashpwd.hash(user.password)
      new_User = models.User(**user.dict())
      db.add(new_User)
      db.commit()
      db.refresh(new_User)
      return new_User

@router.get("/",response_model=List[schemas.UserCreateResponse])
def geT_user(db: Session = Depends(get_db)):
   users = db.query(models.User).all()
   return users

@router.get("/{id}",response_model=schemas.UserCreateResponse)
def get_user(id:int,db: Session = Depends(get_db)):
   User = db.query(models.User).filter(models.User.id == id).first() 
   
   if User is None:
      raise HTTPException (status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id : {id} not found.")
   return User 

@router.delete("/{id}")
def delete_user(id:int, db: Session = Depends(get_db)):
   delete_user = db.query(models.User).filter(models.User.id== id)
   user = delete_user.first()

   if user is None:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found.")
   delete_user.delete(synchronize_session=False) 
   db.commit()
   return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}",response_model=schemas.UserCreateResponse)
def update_user(id:int, user:schemas.UserCreate ,db: Session = Depends(get_db)):
   update_user=db.query(models.User).filter(models.User.id==id)
   if update_user.first() is None:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id :{id} doesnot exist.")
   update_user.update(user.dict(),synchronize_session=False)
   db.commit()
   return update_user.first()