from fastapi.testclient import TestClient

from src.app import activities, app

client = TestClient(app)


def test_unregister_removes_participant():
    activity_name = "Test Activity"
    email = "student@mergington.edu"
    activities[activity_name] = {
        "description": "Test activity",
        "schedule": "Fridays",
        "max_participants": 2,
        "participants": [email, email, "other@mergington.edu"],
    }

    try:
        response = client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email},
        )

        assert response.status_code == 200
        assert activities[activity_name]["participants"] == ["other@mergington.edu"]
    finally:
        del activities[activity_name]


def test_unregister_returns_not_found_for_unregistered_student():
    response = client.delete(
        "/activities/Chess%20Club/signup",
        params={"email": "not-signed-up@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student is not signed up for this activity"
