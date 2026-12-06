import pytest

from app import create_app
from app.extensions import db


@pytest.fixture()
def client():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite://",
        "REDIS_URL": "",
        "CORS_ORIGINS": ["http://localhost:5173"],
    })

    with app.test_client() as client:
        yield client

    with app.app_context():
        db.session.remove()
        db.drop_all()


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_candidates_endpoint(client):
    response = client.get("/api/candidates")
    assert response.status_code == 200
    assert len(response.json) == 3


def test_voter_can_vote_once(client):
    candidates = client.get("/api/candidates").json
    candidate_id = candidates[0]["id"]

    first = client.post(
        "/api/votes",
        json={"voter_id": "voter-001", "candidate_id": candidate_id},
    )
    second = client.post(
        "/api/votes",
        json={"voter_id": "voter-001", "candidate_id": candidate_id},
    )

    assert first.status_code == 201
    assert second.status_code == 409


def test_invalid_candidate_is_rejected(client):
    response = client.post(
        "/api/votes",
        json={"voter_id": "voter-002", "candidate_id": 9999},
    )
    assert response.status_code == 404


def test_results_endpoint(client):
    response = client.get("/api/results")
    assert response.status_code == 200
    assert response.json["total_votes"] == 0
    assert len(response.json["results"]) == 3
