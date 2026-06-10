import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_route(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"Evaluador de Talento AI" in response.data

def test_evaluate_route(client):
    response = client.post('/evaluate', data={
        'job_description': 'Buscamos un desarrollador Python Senior...',
        'cv': 'Experiencia: 5 años en Python, Django, Flask...'
    })
    assert response.status_code == 200
    assert b"Informe Ejecutivo de Evaluaci\xc3\xb3n" in response.data
    assert b"Compatibilidad Global" in response.data
    assert b"85%" in response.data
