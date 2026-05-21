from ..db.session import Base
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone


class Task(Base):
    __tablename__="Task"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    topic = Column(String(255), nullable = False, unique=True)
    description = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), default = lambda: datetime.now(timezone.utc), nullable=False)
    created_by_id = Column(Integer,ForeignKey("User.id"), nullable=False)
    created_by = relationship("User", back_populates="task",uselist=False)
    todo = relationship("Todo", back_populates="task",uselist=True)


class Todo(Base):
    __tablename__="Todo"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    description = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), default = lambda:datetime.now(timezone.utc), nullable=False)
    task_id = Column(Integer,ForeignKey("Task.id"), nullable=False)
    task = relationship("Task", back_populates="todo",uselist=False)
