import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_users_status_code():
    response = requests.get(f"{BASE_URL}/users")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

def test_get_users_returns_list():
    response = requests.get(f"{BASE_URL}/users")
    data = response.json()
    assert isinstance(data, list), "Response should be a list"
    assert len(data) > 0, "User list should not be empty"

def test_get_single_user():
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "name" in data
    assert "email" in data

def test_create_post():
    payload = {
        "title": "Test Post",
        "body": "This is a test post body",
        "userId": 1
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code}"
    data = response.json()
    assert data["title"] == "Test Post"

def test_update_post():
    payload = {"title": "Updated Title"}
    response = requests.patch(f"{BASE_URL}/posts/1", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"

def test_delete_post():
    response = requests.delete(f"{BASE_URL}/posts/1")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

def test_response_time():
    response = requests.get(f"{BASE_URL}/posts")
    assert response.elapsed.total_seconds() < 3, "Response time exceeded 3 seconds"

def test_invalid_endpoint():
    response = requests.get(f"{BASE_URL}/invalid-endpoint")
    assert response.status_code == 404, "Expected 404 for invalid endpoint"

---
