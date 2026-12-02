import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_user_200_and_json():
    resp = requests.get(f"{BASE_URL}/users/1", timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == 1
    assert "@" in data["email"]


def test_create_post_201():
    payload = {"title": "QA Practice", "body": "Testing POST API", "userId": 1}
    resp = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)
    assert resp.status_code == 201
    assert resp.json()["title"] == "QA Practice"


def test_invalid_post_404():
    resp = requests.get(f"{BASE_URL}/posts/999999", timeout=10)
    assert resp.status_code == 404