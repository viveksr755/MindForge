def test_register_success(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "vivek",
            "email": "vivek@example.com",
            "password": "Password@123",
        },
    )

    assert response.status_code == 201

    body = response.json()

    assert "access_token" in body
    assert body["token_type"] == "bearer"


def test_register_duplicate_username():
    pass


def test_login_success(client):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "username": "vivek",
            "password": "Password@123",
        },
    )

    assert response.status_code == 200

    assert "access_token" in response.json()


def test_login_invalid_password(client):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "username": "vivek",
            "password": "WrongPassword",
        },
    )

    assert response.status_code == 401

def test_me_without_token(client):
    response = client.get("/api/v1/auth/me")

    assert response.status_code == 403

def test_me_with_valid_token(client):
    register = client.post(
    "/api/v1/auth/register",
    json={
        "username": "vivek",
        "email": "vivek@example.com",
        "password": "Password@123",
    },
)

    token = register.json()["access_token"]

    response = client.get(
        "/api/v1/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["username"] == "vivek"
    