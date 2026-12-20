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


def test_help_text_under_a_single_field_sits_in_the_field_column():
    # Django renders a one-field row as form-row > div > (flex-container, div.help); the help must be
    # placed in the field column, otherwise it lands in the narrow label column, one word per line.
    from pathlib import Path

    import ara_admin

    css = (Path(ara_admin.__file__).parent / "static/ara_admin/css/forms.css").read_text(encoding="utf-8")
    rule = css[css.index("8. HELP TEXT") :]
    rule = rule[: rule.index("}")]
    assert "div.form-row > div > .help," in rule
    assert "grid-column: 2;" in rule
