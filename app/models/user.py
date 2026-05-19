from sqlalchemy import Column, Integer, String, Boolean
from ..db.session import Base

class User(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    first_name = Column(String(255), nullable=  False)
    last_name = Column(String(255), nullable = False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(100), required=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(String, default="user")