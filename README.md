# django-ara-admin

A modern theme for the Django admin, with dark mode and right-to-left (RTL) support.

> Work in progress. The theme is being built by the students of the PyCourse Django course.

## Installation

```bash
pip install django-ara-admin
```

The theme is in early development (0.x); some admin pages are not styled yet.

Add `ara_admin` to `INSTALLED_APPS`, **before** `django.contrib.admin`:

```python
INSTALLED_APPS = [
    "ara_admin",
    "django.contrib.admin",
    # ...
]
```

## Compatibility

| Django | Python |
|--------|--------|
| 5.2    | 3.10+  |
| 6.0    | 3.12+  |
| 6.1    | 3.12+  |

## Screenshots

_Coming soon._

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
