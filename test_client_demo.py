from app import create_app

app = create_app("testing")

with app.test_client() as client:
    resp = client.post("/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass"
    })
    print("register status:", resp.status_code)

    resp = client.post("/login", json={
        "username": "testuser",
        "password": "testpass"
    })
    print("login status:", resp.status_code)