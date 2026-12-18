import pytest
from playwright.sync_api import Playwright, APIRequestContext

API_HOST = "https://" + "jsonplaceholder." + "typicode.com"

@pytest.fixture
def api_context(playwright: Playwright) -> APIRequestContext:
    # Setup: create reusable API session
    context = playwright.request.new_context(base_url=API_HOST)
    yield context
    # Teardown: cleanly close session after test
    context.dispose()

@pytest.mark.api
def test_get_users_api(api_context: APIRequestContext):
    response = api_context.get("/users/1")
    assert response.status == 200
    body = response.json()
    assert body["id"] == 1
    assert "email" in body

@pytest.mark.api
def test_create_post_api(api_context: APIRequestContext):
    payload = {
        "title": "Playwright API Test",
        "body": "Testing POST endpoint from Pytest",
        "userId": 1,
    }
    response = api_context.post("/posts", data=payload)
    assert response.status == 201
    body = response.json()
    assert body["title"] == "Playwright API Test"

@pytest.mark.api
def test_update_post_api(api_context: APIRequestContext):
    updated_payload = {
        "id": 1,
        "title": "Updated Playwright Title",
        "body": "Updated body content",
        "userId": 1,
    }
    response = api_context.put("/posts/1", data=updated_payload)
    assert response.status == 200
    body = response.json()
    assert body["title"] == "Updated Playwright Title"

@pytest.mark.api
def test_delete_post_api(api_context: APIRequestContext):
    response = api_context.delete("/posts/1")
    assert response.status == 200
