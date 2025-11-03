from fastapi import status,HTTPException,APIRouter,Depends,Response
from .. import schemas,database,OAuth,models
from sqlalchemy.orm import Session
router = APIRouter(
   prefix="/like",
   tags=["Likes"]
)

@router.post("/",status_code=status.HTTP_201_CREATED)
def like_post(like : schemas.likeCreate,db: Session = Depends(database.get_db),current_user =Depends(OAuth.get_current_user) ):
 
 post_exist=db.query(models.Post).filter(models.Post.id == like.post_id).first()
 if post_exist :
  like_query = db.query(models.Like).filter(models.Like.post_id == like.post_id,models.Like.user_id == int(current_user.id))
  found_like = like_query.first()
  if(like.dir == 1):
   if found_like:
     raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"this post with id: {like.post_id} is already liked by the current user with id :{current_user.id}.")
   else:
     new_like = models.Like(post_id = like.post_id,user_id=int(current_user.id))
     db.add(new_like)
     db.commit()
     return {"message":"Liked"}
  else:
   if found_like is None:
    raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"Post with id :{like.post_id} is already unliked by user with id : {current_user.id}")
  like_query.delete(synchronize_session=False)
  db.commit()
  return {"message":"Unliked"}
 else:
  return{"message":f"post with id: {like.post_id} doesnot exist."}
 
