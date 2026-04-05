import pytest
import funtions as f
from application import application


# --- Tests for funtions.py ---

def test_load_file_returns_dict():
    """load_file should return a dictionary."""
    data = f.load_file('./heroes.csv')
    assert isinstance(data, dict)


def test_load_file_record_count():
    """heroes.csv has 6 data rows; the dict should have 6 keys."""
    data = f.load_file('./heroes.csv')
    assert len(data) == 6


def test_load_file_record_fields():
    """Each record should have the expected field keys."""
    data = f.load_file('./heroes.csv')
    expected_keys = ['name', 'gender', 'eye_color', 'race',
                     'hair_color', 'height', 'publisher',
                     'skin_color', 'alignment', 'weight']
    record = data['0']  # A-Bomb
    for key in expected_keys:
        assert key in record


# --- Tests for the Flask endpoints ---

@pytest.fixture
def client():
    """Create a Flask test client."""
    application.testing = True
    with application.test_client() as client:
        yield client


def test_index_route(client):
    """GET / should return 200 and a JSON object with all heroes."""
    response = client.get('/')
    assert response.status_code == 200
    json_data = response.get_json()
    assert isinstance(json_data, dict)
    assert len(json_data) == 6


def test_single_hero_route(client):
    """GET /0 should return 200 and A-Bomb's data."""
    response = client.get('/0')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['name'] == 'A-Bomb'


def test_single_hero_fields(client):
    """GET /1 should return Abe Sapien with correct publisher."""
    response = client.get('/1')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['name'] == 'Abe Sapien'
    assert json_data['publisher'] == 'Dark Horse Comics'
