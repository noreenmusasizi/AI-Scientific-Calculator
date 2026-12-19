from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_calculate_endpoint():
    response = client.post(
        "/api/calculate",
        json={"expression": "2+3"},
    )

    assert response.status_code == 200
    assert response.json()["result"] == "5"


def test_calculate_square_root():
    response = client.post(
        "/api/calculate",
        json={"expression": "sqrt(144)"},
    )

    assert response.status_code == 200
    assert response.json()["result"] == "12"


def test_reject_unsupported_identifier():
    response = client.post(
        "/api/calculate",
        json={"expression": "unknown_function(5)"},
    )

    assert response.status_code == 400


def test_settings_endpoint():
    response = client.get("/api/settings")

    assert response.status_code == 200

    settings = response.json()

    assert settings["angle_mode"] == "RAD"
    assert settings["display_mode"] == "NORM"
    assert settings["decimal_places"] == 2


def test_history_endpoint():
    response = client.get("/api/history")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_memory_endpoint():
    response = client.get("/api/memory")

    assert response.status_code == 200

    memory = response.json()

    assert "A" in memory
    assert "M" in memory


def test_homepage_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert "AI Scientific Calculator" in response.text

def test_update_angle_mode():
    response = client.put(
        "/api/settings",
        json={"angle_mode": "DEG"},
    )

    assert response.status_code == 200
    assert response.json()["angle_mode"] == "DEG"


def test_update_display_mode():
    response = client.put(
        "/api/settings",
        json={"display_mode": "SCI"},
    )

    assert response.status_code == 200
    assert response.json()["display_mode"] == "SCI"


def test_update_decimal_places():
    response = client.put(
        "/api/settings",
        json={"decimal_places": 4},
    )

    assert response.status_code == 200
    assert response.json()["decimal_places"] == 4


def test_update_calculation_mode():
    response = client.put(
        "/api/settings",
        json={"calculation_mode": "STAT"},
    )

    assert response.status_code == 200
    assert response.json()["calculation_mode"] == "STAT"


def test_reject_invalid_angle_mode():
    response = client.put(
        "/api/settings",
        json={"angle_mode": "INVALID"},
    )

    assert response.status_code == 400


def test_reject_invalid_decimal_places():
    response = client.put(
        "/api/settings",
        json={"decimal_places": 20},
    )

    assert response.status_code == 422


def test_store_memory():
    response = client.post(
        "/api/memory/store",
        json={"register": "A", "value": 25},
    )
    assert response.status_code == 200
    assert response.json()["value"] == "25.0"


def test_recall_memory():
    client.post(
        "/api/memory/store",
        json={"register": "B", "value": 40},
    )
    response = client.post(
        "/api/memory/recall",
        json={"register": "B"},
    )
    assert response.status_code == 200
    assert response.json()["value"] == "40.0"


def test_add_memory():
    client.post(
        "/api/memory/store",
        json={"register": "C", "value": 10},
    )
    response = client.post(
        "/api/memory/add",
        json={"register": "C", "value": 5},
    )
    assert response.status_code == 200
    assert response.json()["value"] == "15.0"


def test_subtract_memory():
    client.post(
        "/api/memory/store",
        json={"register": "D", "value": 20},
    )
    response = client.post(
        "/api/memory/subtract",
        json={"register": "D", "value": 5},
    )
    assert response.status_code == 200
    assert response.json()["value"] == "15.0"


def test_clear_memory():
    client.post(
        "/api/memory/store",
        json={"register": "E", "value": 50},
    )
    response = client.post(
        "/api/memory/clear",
        json={"register": "E"},
    )
    assert response.status_code == 200
    assert response.json()["value"] == "0"


def test_clear_all_memory():
    client.post(
        "/api/memory/store",
        json={"register": "F", "value": 100},
    )
    response = client.post("/api/memory/clear-all")
    assert response.status_code == 200
    assert all(value == "0" for value in response.json().values())
