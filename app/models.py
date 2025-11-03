from .database import Base
from sqlalchemy.sql.expression import text
from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__="User"
    id = Column(Integer,primary_key=True,nullable=False) 
    name=Column(String,nullable=False)
    email=Column(String,unique=True,nullable=False)
    password = Column(String,nullable=False)
    created_at = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
class Post(Base):
    __tablename__ ="Posts"
    id = Column(Integer,primary_key=True,nullable=False)
    title = Column(String,nullable=False)
    content = Column(String,nullable=False)
    published = Column(Boolean,server_default=text("True"),nullable=False)
    created_at = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    owner_id= Column(Integer,ForeignKey("User.id",ondelete="CASCADE"),nullable =False)
    owner = relationship("User")

class Like(Base):
    __tablename__="Likes"
    post_id=Column(Integer,ForeignKey("Posts.id",ondelete="CASCADE"),primary_key=True,nullable=False)
    user_id=Column(Integer,ForeignKey("User.id",ondelete="CASCADE"),primary_key=True,nullable=False)