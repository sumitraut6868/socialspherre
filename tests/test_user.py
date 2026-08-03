def test_profile(client):

    response = client.get("/users/me")

    assert response.status_code in [200,401]