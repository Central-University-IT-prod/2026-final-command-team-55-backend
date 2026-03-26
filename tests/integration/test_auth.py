import pytest


@pytest.mark.asyncio
async def test_register_user(async_client):
    response = await async_client.post(
        "/api/auth/register",
        json={"email": "test@example.com", "password": "password123"}
    )
    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"


@pytest.mark.asyncio
async def test_login_user(async_client):
    # Создаем пользователя
    await async_client.post(
        "/api/auth/register",
        json={"email": "login@example.com", "password": "password123"}
    )
    # Логинимся (FastAPI OAuth2 форма требует data, а не json)
    response = await async_client.post(
        "/api/auth/login",
        data={"username": "login@example.com", "password": "password123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
