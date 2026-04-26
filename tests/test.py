import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page_loads(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Event Registration' in response.data

def test_health_endpoint(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert b'ok' in response.data

def test_registration_success(client):
    response = client.post('/', data={
        'name': 'Alice',
        'email': 'alice@example.com',
        'event': 'AI Workshop'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Successfully registered' in response.data

def test_missing_fields(client):
    response = client.post('/', data={
        'name': '',
        'email': '',
        'event': ''
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'required' in response.data