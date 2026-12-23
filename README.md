# Puddle Marketplace

Puddle is a Django marketplace for giving second-hand items a new home. Visitors can browse listings, filter and search the market, view listing details, and contact sellers. Registered users can create and manage listings and have private conversations with prospective buyers.

## Features

- Responsive catalogue with keyword search and category filters
- Product detail pages with related listings
- Account sign-up, sign-in, and sign-out
- Authenticated listing creation, editing, ownership checks, and POST-only deletion
- Image uploads (PNG, JPEG, and WebP; maximum 5 MB)
- Seller/buyer conversations with access restricted to conversation members
- Seller dashboard for managing listings
- Django admin at `/admin/`
- Curated local catalogue images for the sample marketplace

## Technology

- Python and Django 5.1–5.2
- SQLite for local development
- Pillow for image upload support
- Django templates and project-local CSS

## Project structure

```text
core/           Landing page, authentication, contact page, shared layout and styles
item/           Categories, listings, forms, search/filter views, and listing templates
conversation/   Buyer/seller conversations and messages
dashboard/      Signed-in seller dashboard
puddle/         Django project configuration and root URL routing
media/          Development uploads and curated catalogue imagery
```

## Getting started

### Prerequisites

- Python 3.10 or newer
- `pip`
- Git Bash, WSL, macOS, or Linux for the one-command launcher (optional)

### Quick start

The included launcher creates a virtual environment when needed, installs dependencies, applies migrations, and starts the development server:

```bash
bash run.sh
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in a browser.

To use a different address or port:

```bash
HOST=0.0.0.0 PORT=8001 bash run.sh
```

### Manual setup

```bash
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install and run:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo  # optional: sample listings
python manage.py runserver
```

## Configuration

Copy `.env.example` to `.env` and set values appropriate for your environment. The application reads configuration from environment variables, so load this file using your deployment platform or shell tooling.

| Variable | Purpose |
| --- | --- |
| `DJANGO_DEBUG` | `true` for local development; set to `false` in production. |
| `DJANGO_SECRET_KEY` | Required in production. Use a long, unique random value. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames allowed by Django. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Comma-separated trusted origins for cross-site POST requests, such as `https://example.com`. |

When `DJANGO_DEBUG=false`, the app enables secure session and CSRF cookies, HSTS, HTTPS redirects, and requires `DJANGO_SECRET_KEY`.

## Main routes

| Route | Description |
| --- | --- |
| `/` | Landing page and newest listings |
| `/items/` | Browse, search, and filter listings |
| `/items/new/` | Create a listing (signed-in users) |
| `/items/<id>/` | Listing details |
| `/items/<id>/edit/` | Edit the owner’s listing |
| `/dashboard/` | Current user’s listings |
| `/inbox/` | Current user’s conversations |
| `/signup/`, `/login/`, `/logout/` | Account routes |
| `/contact/` | Contact page |
| `/admin/` | Django administration |

## Data and media

- The local development database is `db.sqlite3`. It is created by `migrate` and ignored by Git.
- `python manage.py seed_demo` adds six sample listings when the marketplace is empty. The launcher runs it for you.
- User-uploaded files are served from `media/` only while `DEBUG=true`.
- Production deployments must serve `MEDIA_URL` files through their web server or object storage; Django should not serve user uploads directly in production.
- The bundled product photos live in `media/catalog_images/`. Other files under `media/` remain ignored by Git so personal uploads are not committed accidentally.

To create an administrator account locally:

```bash
python manage.py createsuperuser
```

## Tests

Run the automated test suite with:

```bash
python manage.py test
```

The tests cover core page rendering and sign-up, listing validation and ownership protections, and conversation access and message creation.

## Production checklist

Before deploying:

1. Set `DJANGO_DEBUG=false`.
2. Set a unique `DJANGO_SECRET_KEY` and correct `DJANGO_ALLOWED_HOSTS`.
3. Configure HTTPS and add its public origin to `DJANGO_CSRF_TRUSTED_ORIGINS` if needed.
4. Run `python manage.py migrate`.
5. Run `python manage.py collectstatic` and serve `STATIC_ROOT` with your web server or CDN.
6. Configure persistent media storage for user uploads.
7. Use a production WSGI/ASGI server instead of `manage.py runserver`.

## License

No license has been specified for this repository. Add one before distributing or accepting external contributions.
