from sqlalchemy import Column, Integer, String
from ..db.session import Base

class User(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    first_name = Column(String(255), nullable=  False)
    last_name = Column(String(255), nullable = False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    