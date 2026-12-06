from fastapi.testclient import TestClient
from app.config import Settings, get_settings
from app.main import create_app


def test_health_returns_ok():
    app = create_app()
    app.dependency_overrides[get_settings] = lambda: Settings(
        app_env="test", apthropic_api_key="test_key"
    )
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "app_env": "test"}
