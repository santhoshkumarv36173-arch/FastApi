from database import base
from sqlalchemy import Column, Integer, String, Boolean

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nunllable=False)
    description = Column(String)
    completed = Column(Boolean, default=False)