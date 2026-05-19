from src.app import activities


def test_root_redirects_to_static_index(client):
    # Arrange
    path = "/"

    # Act
    response = client.get(path, follow_redirects=False)

    # Assert
    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_activity_payload(client):
    # Arrange
    path = "/activities"

    # Act
    response = client.get(path)
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert isinstance(payload, dict)
    assert "Chess Club" in payload
    assert "participants" in payload["Chess Club"]


def test_signup_adds_participant(client):
    # Arrange
    activity = "Chess Club"
    new_email = "new.student@mergington.edu"
    path = f"/activities/{activity}/signup"

    # Act
    response = client.post(path, params={"email": new_email})

    # Assert
    assert response.status_code == 200
    assert response.json()["message"] == f"Signed up {new_email} for {activity}"
    assert new_email in activities[activity]["participants"]


def test_signup_duplicate_participant_returns_400(client):
    # Arrange
    activity = "Chess Club"
    existing_email = "michael@mergington.edu"
    path = f"/activities/{activity}/signup"

    # Act
    response = client.post(path, params={"email": existing_email})

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up"


def test_signup_unknown_activity_returns_404(client):
    # Arrange
    activity = "Unknown Club"
    email = "student@mergington.edu"
    path = f"/activities/{activity}/signup"

    # Act
    response = client.post(path, params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_removes_participant(client):
    # Arrange
    activity = "Chess Club"
    existing_email = "michael@mergington.edu"
    path = f"/activities/{activity}/signup"

    # Act
    response = client.delete(path, params={"email": existing_email})

    # Assert
    assert response.status_code == 200
    assert response.json()["message"] == f"Unregistered {existing_email} from {activity}"
    assert existing_email not in activities[activity]["participants"]


def test_unregister_non_enrolled_participant_returns_404(client):
    # Arrange
    activity = "Chess Club"
    missing_email = "not.enrolled@mergington.edu"
    path = f"/activities/{activity}/signup"

    # Act
    response = client.delete(path, params={"email": missing_email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Student is not signed up for this activity"


def test_unregister_unknown_activity_returns_404(client):
    # Arrange
    activity = "Unknown Club"
    email = "student@mergington.edu"
    path = f"/activities/{activity}/signup"

    # Act
    response = client.delete(path, params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
