# Example Project

## Requirements

- Python 3.12+
- uv (recommended) or pip

## Setup (run from the repository root)

Create a virtual environment and install the package from the **repository root**
(the folder that contains `pyproject.toml`), not from inside `example/`:

```bash
uv venv
```

Activate it:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (cmd)
.venv\Scripts\activate.bat

# Windows (Git Bash)
source .venv/Scripts/activate

# Linux / macOS
source .venv/bin/activate
```

Install the package in editable mode with test dependencies:

```bash
uv pip install -e . pytest pytest-django
```

Or with plain pip:

```bash
pip install -e . pytest pytest-django
```

## Run the example

After installation, move into the `example/` folder and run the commands:

```bash
cd example
python manage.py migrate
python manage.py loaddata demo
python manage.py createsuperuser
python manage.py runserver
```

Open <http://127.0.0.1:8000/admin>.

The fixture `demo.json` loads 4 publishers, 8 authors, 20 books, and 10 reviews.

You can also run every command through uv without activating the
environment (still from inside `example/`):

```bash
uv run python manage.py migrate
uv run python manage.py loaddata demo
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

## Tests

From inside `example/`, with the environment activated:

```bash
python manage.py test demo
```

Or through uv:

```bash
uv run python manage.py test demo
```