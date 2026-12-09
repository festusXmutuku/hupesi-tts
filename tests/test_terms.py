"""First-launch terms acceptance is local + versioned + recoverable."""
import json

import pytest
from fastapi.testclient import TestClient

from apps import terms
from apps import web_stream as ws


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(terms, "terms_path", lambda: tmp_path / "terms-accepted.json")
    return TestClient(ws.app)


def test_first_launch_requires_acceptance_and_shows_content(client):
    body = client.get("/api/terms").json()
    assert body["accepted"] is False
    assert body["version"] == terms.TERMS_VERSION
    assert "Terms of Use - Hupesi TTS" in body["text"]


def test_acceptance_is_remembered(client):
    assert client.post("/api/terms/accept").json()["accepted"] is True
    assert client.get("/api/terms").json()["accepted"] is True
    saved = json.loads(terms.terms_path().read_text(encoding="utf-8"))
    assert saved == {"terms_version": terms.TERMS_VERSION}


def test_version_change_requires_acceptance_again(client, monkeypatch):
    client.post("/api/terms/accept")
    monkeypatch.setattr(terms, "TERMS_VERSION", "2.0")
    assert client.get("/api/terms").json()["accepted"] is False


def test_corrupt_file_is_treated_as_unaccepted(client):
    terms.terms_path().write_text("{invalid", encoding="utf-8")
    assert client.get("/api/terms").json()["accepted"] is False


def test_terms_version_matches_file():
    assert f"Terms version: **{terms.TERMS_VERSION}**" in terms.terms_text()


def test_terms_are_not_in_public_api():
    assert "/api/terms" not in ws.app.openapi()["paths"]


def test_plain_text_installer_terms(tmp_path):
    import make_terms_txt

    out = make_terms_txt.write(tmp_path / "DIEU-KHOAN.txt")
    raw = out.read_bytes()
    assert raw.startswith(b"\xef\xbb\xbf")  # UTF-8 BOM for installer rendering.
    text = raw.decode("utf-8-sig")
    assert "Terms of Use - Hupesi TTS" in text
    assert "**" not in text and "# " not in text


def test_terms_are_packaged_and_synchronized():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    for script in ("build_desktop_exe.bat", "build_linux.sh", "build_macos.sh"):
        assert "DIEU-KHOAN.md" in (root / "scripts" / script).read_text(encoding="utf-8"), script
    assert "LicenseFile=build\\DIEU-KHOAN.txt" in (root / "scripts" / "installer.iss").read_text(encoding="utf-8")
