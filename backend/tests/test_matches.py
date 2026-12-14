from rugby_analysis.api import matches
from rugby_analysis.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_upload_valid_video(tmp_path, monkeypatch):
    monkeypatch.setattr(matches, "MATCHES_DIR", tmp_path)

    response = client.post(
        "/api/matches",
        files={"video": ("clip.mp4", b"fake video bytes", "video/mp4")},
        data={"camera_type": "fixed"},
    )

    assert response.status_code == 201
    match_id = response.json()["id"]

    assert(tmp_path / f"{match_id}.mp4").exists()

def test_upload_invalid_camera_type(tmp_path, monkeypatch):
    monkeypatch.setattr(matches, "MATCHES_DIR", tmp_path)

    response = client.post(
        "/api/matches",
        files={"video": ("clip.mp4", b"fake video bytes", "video/mp4")},
        data={"camera_type": "banana"},
        )

    assert response.status_code == 422

def test_upload_invalid_file_type(tmp_path, monkeypatch):
    monkeypatch.setattr(matches, "MATCHES_DIR", tmp_path)

    response = client.post(
        "/api/matches",
        files={"video": ("clip.mp4", b"fake video bytes", "text/plain")},
        data={"camera_type": "fixed"},
    )

    assert response.status_code == 415
    assert list(tmp_path.iterdir()) == []