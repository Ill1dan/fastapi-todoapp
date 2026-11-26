from test.test_main import client
from main import app
from fastapi import status
from router.auth import get_current_user
from database import SessionLocal
from models import Todos

def override_get_current_user():
    return {
        "id": 1,
        "username": "testuser"
    }

def test_todos():
    db = SessionLocal()

    db.query(Todos).filter(Todos.id == 201).delete()

    todo = Todos(
        id = 201,
        title = "Test Todo",
        description = "This is a test todo",
        priority = 3,
        completed = False,
        owner_id = 1
    )

    db.add(todo)
    db.commit()

app.dependency_overrides[get_current_user] = override_get_current_user

def test_read_todos():
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK

def test_read_specific_todo():
    response = client.get("/todos/201")
    assert response.status_code == status.HTTP_200_OK

def test_create_todo():
    db = SessionLocal()
    db.query(Todos).filter(Todos.id == 202).delete()
    db.commit()

    new_todo = {
        "id": 202,
        "title": "New Test Todo",
        "description": "This is a new test todo",
        "priority": 2,
        "completed": False
    }
    response = client.post("/create/", json=new_todo)
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json() == {"message": "Todo created successfully"}

def test_update_todo():
    update_data = {
        "title": "Updated Test Todo",
        "description": "This is an updated test todo",
        "priority": 4,
        "completed": True
    }
    response = client.put("/update/201", json=update_data)
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Todo updated successfully"}

def test_delete_todo():
    response = client.delete("/delete/201")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Todo deleted successfully"}