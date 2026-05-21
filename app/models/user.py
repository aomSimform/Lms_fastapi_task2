from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from ..db.session import Base

class User(Base):
    __tablename__ = "User"
    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    first_name = Column(String(255), nullable=  False)
    last_name = Column(String(255), nullable = False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(100), nullable=False)
    is_active = Column(Boolean, default=True)
    profile = relationship("Profile", back_populates="user", uselist=False)
    task = relationship("Task",back_populates="created_by",uselist=True)

class Profile(Base):
    __tablename__="Profile"
    id = Column(Integer,primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("User.id"), unique=True, nullable=False)
    bio = Column(String(255))
    address = Column(String(255))
    phone = Column(Integer)
    role = Column(String, default="user")
    user = relationship("User",back_populates="profile", uselist=False)