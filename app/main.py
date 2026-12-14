from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Taskflow")


class TodoCreate(BaseModel):
    title: str


class Todo(BaseModel):
    id: int
    title: str
    done: bool = False


todos: list[Todo] = []
next_id = 1


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/todos")
def list_todos():
    return todos


@app.post("/todos", status_code=201)
def create_todo(data: TodoCreate):
    global next_id
    todo = Todo(id=next_id, title=data.title)
    todos.append(todo)
    next_id += 1
    return todo


@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.patch("/todos/{todo_id}/done")
def mark_done(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            todo.done = True
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            todos.remove(todo)
            return
    raise HTTPException(status_code=404, detail="Todo not found")