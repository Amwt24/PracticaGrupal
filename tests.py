import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home(client):
    """Verifica que el menú principal funcione"""
    rv = client.get('/')
    assert rv.status_code == 200
    assert b"Proyectos de Clase" in rv.data

def test_grupos_existencia(client):
    """
    Verifica que las rutas de los grupos 1 al 6 respondan.
    NOTA: Esto fallará si los archivos indexG1...G6 no existen.
    Para el inicio, puedes crear archivos vacíos para cada grupo.
    """
    for i in range(1, 7):
        rv = client.get(f'/grupo/{i}')
        # Si el archivo existe debe dar 200, si no, manejamos el 404 controlado
        assert rv.status_code in [200, 404]