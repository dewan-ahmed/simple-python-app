import pytest

from app import app


def test_redirect_rejects_external_target():
    client = app.test_client()

    response = client.get('/redirect', query_string={'target': 'https://evil.example'})

    assert response.status_code == 302
    assert response.headers['Location'] == '/'


@pytest.mark.parametrize('target', ['//evil.example', '/\\evil.example', 'javascript:alert(1)'])
def test_redirect_rejects_unsafe_targets(target):
    client = app.test_client()

    response = client.get('/redirect', query_string={'target': target})

    assert response.status_code == 302
    assert response.headers['Location'] == '/'


def test_redirect_allows_local_target():
    client = app.test_client()

    response = client.get('/redirect', query_string={'target': '/dashboard?tab=activity'})

    assert response.status_code == 302
    assert response.headers['Location'] == '/dashboard?tab=activity'


def test_redirect_defaults_to_root():
    client = app.test_client()

    response = client.get('/redirect')

    assert response.status_code == 302
    assert response.headers['Location'] == '/'
