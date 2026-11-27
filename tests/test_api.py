import pytest
from app import create_app

@pytest.fixture
def client(tmp_path):

    app = create_App({"TESTING":True,"SECRET_KEY":"test-key","DATABASE_URL":("sqlite:///"+str(tmp+path / "test.db"))})

    return app.test_client()

def test_create_task(client):

    response = client.post("/api/tasks", json={
        "title": "Learn Python",
        "priority": "high"
    })

    assert response.status_code == 201
    assert response.json["title"] == "Learn Python"

def test_get_tasks(client):

    response = client.get("/api/tasks")

    assert response.status_code == 200
    assert isinstance(response.json, list)




def test_update_task(client):

    task = client.post("/api/tasks", json={
        "title": "Practice coding"
    }).json

    response = client.patch(
        f"/api/tasks/{task['id']}",
        json={"completed": True}
    )

    assert response.status_code == 200
    assert response.json["completed"] is True


def test_delete_task(client):

    task = client.post("/api/tasks", json={
        "title": "Test task"
    }).json

    response = client.delete(
        f"/api/tasks/{task['id']}"
    )

    assert response.status_code == 204


def test_invalid_task(client):

    response = client.post("/api/tasks", json={
        "title": ""
    })

    assert response.status_code == 400