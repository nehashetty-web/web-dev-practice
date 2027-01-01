
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# HOME API
@app.get("/")
def home():
    return {"message": "Hello Neha!"}


# USER MODEL
class User(BaseModel):
    name: str
    age: int


# USER APIs
@app.post("/users")
def create_user(user: User):
    return user


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}


@app.get("/search")
def search_user(name: str):
    return {"name": name}


@app.put("/users/{user_id}")
def update_user(user_id: int):
    return {"message": f"User {user_id} updated"}


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    return {"message": f"User {user_id} deleted"}


# NOTES API
class Note(BaseModel):
    title: str
    content: str


notes = []
next_id = 1


# CREATE NOTE
@app.post("/notes")
def create_note(note: Note):
    global next_id

    new_note = {
        "id": next_id,
        "title": note.title,
        "content": note.content
    }

    notes.append(new_note)
    next_id += 1

    return new_note
