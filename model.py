from pydantic import BaseModel, Field


class Todo(BaseModel):

    title: str
    iscompleted: bool = False


class UpdateTodo(BaseModel):
    title: str
