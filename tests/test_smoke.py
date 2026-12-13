import pytest


@pytest.mark.django_db
def test_login_page_loads_theme(client):
    response = client.get("/admin/login/")
    assert response.status_code == 200
    assert b"ara_admin/css/tokens.css" in response.content


@pytest.mark.django_db
def test_index_loads_theme(admin_client):
    response = admin_client.get("/admin/")
    assert response.status_code == 200
    assert b"ara_admin/css/tokens.css" in response.content
