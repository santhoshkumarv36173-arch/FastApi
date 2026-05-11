from pydantic import BaseModel
class Task(BaseModel):
   title: str
   description: str | None = None
   completed: bool = False
class TodoCreate(TodoBase):
   pass

class Todo(TodoBase):
   id: int

   class Config:
      orm_mode = True