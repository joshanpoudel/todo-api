from fastapi import FastAPI, Depends
from model import Todo, UpdateTodo
from database import session, engine
from sqlalchemy.orm import Session
import database_model
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Todo API")
database_model.Base.metadata.create_all(bind=engine)
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def todos():
    return "Welcome to the Todos"


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db = session()
    db.commit()


init_db()


@app.get("/todos")
def list_all_todos(db: Session = Depends(get_db)):
    db_todos = db.query(database_model.Todo).all()
    return db_todos


@app.get("/todos/{id}")
def get_todo_by_id(id=int, db: Session = Depends(get_db)):
    db_todo = db.query(database_model.Todo).filter(database_model.Todo.id == id).first()
    if db_todo:
        return db_todo
    return "Todo not Found"


@app.post("/todos")
def add_todo(todo: Todo, db: Session = Depends(get_db)):
    db.add(database_model.Todo(**todo.model_dump()))
    db.commit()
    return todo


@app.put("/todos/{id}")
def update_todo(id: int, todo: UpdateTodo, db: Session = Depends(get_db)):
    db_todo = db.query(database_model.Todo).filter(database_model.Todo.id == id).first()
    if db_todo:
        db_todo.title = todo.title
        db.commit()
        return "Todo Update successfully"
    else:
        return "Todo not Found"


@app.delete("/todos/{id}")
def delete_todo(id: int, db: Session = Depends(get_db)):
    db_todo = db.query(database_model.Todo).filter(database_model.Todo.id == id).first()
    if db_todo:
        db.delete(db_todo)
        db.commit()
        return "Todo Deleted"
    else:
        return "No Todo Deleted"


@app.patch("/todos/{id}")
def patch_todo(id: int, db: Session = Depends(get_db)):
    db_todo = db.query(database_model.Todo).filter(database_model.Todo.id == id).first()
    if db_todo:
        db_todo.iscompleted = not db_todo.iscompleted
        db.commit()
        return "Todo Updated"
    else:
        return "Todo not found"
