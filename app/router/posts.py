from fastapi import Response,status,HTTPException,Depends,APIRouter
from  .. import models,schemas
from ..database import get_db
from  sqlalchemy.orm import Session,joinedload
from typing import List
from ..OAuth import get_current_user
from typing import Optional,List
from sqlalchemy import func

router = APIRouter(
   prefix= "/posts",
   tags=['Posts']
)



@router.get("/all",response_model=List[schemas.PostWithLikes])
def first_post(db:Session = Depends(get_db),current_user=  Depends(get_current_user),skip:int = 0,limit:int=10,searchtitle :Optional[str] = "", ):
   #  cursor.execute("""SELECT * FROM POSTS""")
   #  POSTS = cursor.fetchall()
   # print(limit)
   # print(skip)
   POSTS = (
        db.query(models.Post, func.count(models.Like.post_id).label("total_likes"))
        .outerjoin(models.Like, models.Like.post_id == models.Post.id)
        .filter(models.Post.title.ilike(f"%{searchtitle}%"))
        .group_by(models.Post.id)
        .offset(skip)
        .limit(limit)
        .all()
    )

   response_data = [
    schemas.PostWithLikes(post=post, total_likes=total_likes)
    for post, total_likes in POSTS
   ] 

   return response_data

      
@router.get("/",response_model=List[schemas.PostWithLikes])
def first_post(db:Session = Depends(get_db),current_user=  Depends(get_current_user)):
   #  cursor.execute("""SELECT * FROM POSTS""")
   #  POSTS = cursor.fetchall()
   POSTS = (db.query(models.Post,func.count(models.Like.post_id).label("total_likes")).outerjoin(models.Like,models.Post.id==models.Like.post_id).filter(models.Post.owner_id == int(current_user.id)).group_by(models.Post.id).all())
   response_data = [
    schemas.PostWithLikes(post=post, total_likes=total_likes)
    for post, total_likes in POSTS
   ] 
   return response_data

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.PostResponse) 
def create_post(new_post : schemas.CreatePost,db: Session = Depends(get_db),current_user =  Depends(get_current_user)):
   # cursor.execute("""INSERT INTO POSTS (title,content,published) VALUES (%s,%s,%s) RETURNING * """,(new_post.title,new_post.content,new_post.published))
   # post = cursor.fetchone()
   # conn.commit() 

   #using post basemodel and setting it manually
   #post = models.Post(title=new_post.title,content=new_post.content,published=new_post.published)
   
   #converting the basemodel into the dict and then using it
   # print(current_user.id)
   # print(current_user.email)
   post = models.Post(owner_id = current_user.id,**new_post.dict())
   #print(current_user)
   #the below code is necessary for both upper code and the above it
   db.add(post)
   db.commit()
   db.refresh(post) #returning statement 
   post_with_owner = db.query(models.Post).options(joinedload(models.Post.owner)).filter(models.Post.id == post.id).first()

   return post_with_owner

@router.get("/{id}",response_model=schemas.PostWithLikes)
def get_post(id : int,db: Session = Depends(get_db),current_user =  Depends(get_current_user)) :  
   # cursor.execute("""SELECT * FROM POSTS WHERE id = %s """,(id,))
   # post = cursor.fetchone()  
   post_with_likes = db.query(models.Post,func.count(models.Post.id).label("total_likes")).outerjoin(models.Like,models.Post.id==models.Like.post_id).filter(models.Post.id == id).group_by(models.Post.id).first()


   if not post_with_likes:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post  with id:{id} not found ");

   post, total_likes = post_with_likes

   response_data = schemas.PostWithLikes(
    post=schemas.PostResponse.model_validate(post,from_attributes=True),
    total_likes=total_likes
    )   
   return response_data
   

@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db: Session = Depends(get_db),current_user =  Depends(get_current_user)) :
   # cursor.execute("""DELETE FROM POSTS WHERE id = %s RETURNING * """,(id,))
   # deleted = cursor.fetchone()
   # conn.commit()

   #second method
   post = db.query(models.Post).filter(models.Post.id == id)

   if post.first() == None:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail = f"post with id:{id} was not found.")
   if post.first().owner_id != current_user.id:
      raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"you are not allowed to delete the post with id:{id}")
   post.delete(synchronize_session=False)
   db.commit()
   return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}",response_model=schemas.PostResponse)
def update_post(id:int,post:schemas.PostBase,db: Session = Depends(get_db),current_user=  Depends(get_current_user)) :
   
   # cursor.execute("""UPDATE POSTS SET title = %s,content = %s,published = %s WHERE id = %s RETURNING * """,(post.title,post.content,post.published,id))
   # post = cursor.fetchone()
   # conn.commit()

  #second method
   
   post_query=db.query(models.Post).filter(models.Post.id == id)
   Post = post_query.first()
   if Post is None :
       raise HTTPException (status_code=status.HTTP_404_NOT_FOUND,detail= "post is not available.")
   if Post.owner_id !=current_user.id:
      raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"you are not allowed to update the post with id:{id}")
   post_query.update(post.dict(),synchronize_session=False)
   db.commit()

   return Post
   