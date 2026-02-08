from pickle import DICT

from pydantic import BaseModel, Field

class Todo(BaseModel):
    title: str
    completed: bool = False


class TodoInDb(Todo):
    id: str



