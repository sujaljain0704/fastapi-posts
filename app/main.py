from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from  . import models
from .database import engine
from .router import user,posts,authenticate,likes
   

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["*"]
app.add_middleware(
   CORSMiddleware,
   allow_origins=origins ,
   allow_credentials=True,
   allow_methods=["*"],
   allow_headers = ["*"],

)


@app.get("/")
def print():
   return {"message":"HELLO WORLD!"}


app.include_router(posts.router)
      
app.include_router(user.router)

app.include_router(authenticate.router)

app.include_router(likes.router)