# django-ara-admin

A Persian-inspired theme for the Django admin: turquoise and lapis colours,
the Vazirmatn font, light and dark mode, full right-to-left (RTL) support,
and a footer with a city skyline around Persepolis (Takht-e Jamshid).

It changes only how the admin looks. Your models, admin classes and URLs stay
as they are.

![Admin dashboard](https://raw.githubusercontent.com/meysamShabany/django-ara-admin/main/docs/screenshots/dashboard.png)

## Installation

```bash
pip install django-ara-admin
```

Add `ara_admin` to `INSTALLED_APPS`, **before** `django.contrib.admin`:

```python
INSTALLED_APPS = [
    "ara_admin",
    "django.contrib.admin",
    # ...
]
```

In production, collect the static files after installing or upgrading:

```bash
python manage.py collectstatic --noinput
```

## What it styles

- **Dashboard:** app groups as cards with quick "Add" and "Change" buttons, and
  a recent actions card.
- **Header:** site name with a shamseh, user avatar, theme switch, and a menu
  button on small screens.
- **Sidebar:** app groups, the current page, quick "Add" links and the filter.
- **Change lists:** search, actions, results table, filters, date hierarchy,
  pagination, and a scrollable table on phones.
- **Forms:** fieldsets, fields, inlines, the submit row, and the widgets: date
  and time pickers, related-field buttons, the two-column selector and
  autocomplete fields.
- **Login page:** a lapis arch with a gold edge on a girih pattern.
- **Footer:** a Persian skyline with Persepolis, lined up with the sidebar.
- **Font:** Vazirmatn for Persian and Latin text.

Light, dark and automatic modes follow Django's own theme switch. Every colour
comes from `--ara-*` CSS variables, and pages work with a strict Content
Security Policy (no inline styles or `data:` URIs).

## Screenshots

| Login | Change list |
|---|---|
| ![Login](https://raw.githubusercontent.com/meysamShabany/django-ara-admin/main/docs/screenshots/login.png) | ![Change list](https://raw.githubusercontent.com/meysamShabany/django-ara-admin/main/docs/screenshots/change-list.png) |
| **Dark mode** | **Change form (dark)** |
| ![Dashboard in dark mode](https://raw.githubusercontent.com/meysamShabany/django-ara-admin/main/docs/screenshots/dashboard-dark.png) | ![Change form in dark mode](https://raw.githubusercontent.com/meysamShabany/django-ara-admin/main/docs/screenshots/change-form-dark.png) |
| **Persian (RTL)** | **Footer** |
| ![Persian change list](https://raw.githubusercontent.com/meysamShabany/django-ara-admin/main/docs/screenshots/persian-rtl.png) | ![Footer](https://raw.githubusercontent.com/meysamShabany/django-ara-admin/main/docs/screenshots/footer.png) |

On a phone:

<img src="https://raw.githubusercontent.com/meysamShabany/django-ara-admin/main/docs/screenshots/mobile.png" alt="Change list on a phone" width="300">

## Compatibility

| Django | Python |
|--------|--------|
| 5.2    | 3.10+  |
| 6.0    | 3.12+  |
| 6.1    | 3.12+  |

## Try it locally

```bash
git clone https://github.com/meysamShabany/django-ara-admin.git
cd django-ara-admin
pip install -e . && pip install pytest pytest-django
cd example
python manage.py migrate
python manage.py loaddata demo
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/admin/. Run the tests from the project root with `pytest`.

## Credits

Built by the students of the PyCourse Django course
([pycourse.ir](https://pycourse.ir)), led by Meisam Shabany:

- [@fatemeamerian](https://github.com/fatemeamerian): colour tokens and the Vazirmatn font
- [@mohammad-salimi007](https://github.com/mohammad-salimi007): dark mode and form widgets
- [@NEXEN-FORGE](https://github.com/NEXEN-FORGE): Persian images and the header
- [@pourya-shahrabady](https://github.com/pourya-shahrabady): example project, the sidebar and the dashboard
- [@ReyhaneNaemi](https://github.com/ReyhaneNaemi): forms and the login page
- [@Toni618](https://github.com/Toni618): change lists and the mobile layout

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
