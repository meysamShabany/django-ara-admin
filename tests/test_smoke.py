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


@pytest.mark.django_db
def test_footer_skyline_on_admin_pages(admin_client):
    response = admin_client.get("/admin/")
    assert b"ara_admin/css/footer.css" in response.content
    assert b'class="ara-footer"' in response.content


@pytest.mark.django_db
def test_footer_skyline_not_in_popups(admin_client):
    response = admin_client.get("/admin/auth/group/add/?_popup=1")
    assert response.status_code == 200
    assert b'class="ara-footer"' not in response.content
