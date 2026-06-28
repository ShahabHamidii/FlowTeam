# Flow Team — Creative Agency Landing (Django)

Flow Team is a small, opinionated Django-powered landing site and portfolio for a creative agency. It provides a polished single-page site with sections for hero, about, portfolio, skills, certificates, and contact — plus a minimal Django backend (models + JSON contact endpoint) to store submissions and serve media/static assets.

## Stack
- Language(s): Python (Django) + HTML/CSS/JS front-end assets
- Framework / runtime: Django 5.x (project was generated with Django 5.2.4)
- Notable libraries: Django (builtin ORM, templating, admin). Front-end styles & scripts live in static assets (templatemo theme files included).

## Key features
- Responsive, theme-aware single-page landing template (templates/index.html).
- Models: Project, Contact, Skill, Certificate, Teaches (projects_app/models.py) for portfolio and site content.
- Contact endpoint: POST /contact/ accepts JSON payload and saves Contact entries (projects_app.views.contact_view).
- Static assets packaged in `assest/` (CSS, JS, images, videos) and media uploaded to `media/`.
- Simple admin-ready site (Django admin can be used to manage models).

## Quick repository layout (top-level)



## How it fits together
- FlowTeam/ contains project settings (FlowTeam/settings.py), global URLs (FlowTeam/urls.py) and a simple view that renders the front page.
- projects_app/ holds models (Project, Contact, Skill, Certificate, Teaches), the contact API, and simple admin registration.
- templates/index.html is a single, comprehensive template that reads QuerySets (projects, skills, certificates, teaches) and renders the UI using static assets from `assest/`.
- Static files are served from `assest` during development (STATICFILES_DIRS), media files are saved under `media/` (MEDIA_ROOT).

## Getting started (local development)
Note: There is no requirements file in the repository. The project was generated for Django 5.x; below are the minimal steps to run it locally.

1. Clone
   git clone https://github.com/ShahabHamidii/FlowTeam.git
   cd FlowTeam

2. Create virtualenv and install Django (example)
   python -m venv .venv
   source .venv/bin/activate     # Windows: .venv\Scripts\activate
   pip install "Django==5.2.4"

   If you use extra packages later, add them to a requirements.txt

3. Apply migrations and create a superuser
   python manage.py migrate
   python manage.py createsuperuser

4. Run development server
   python manage.py runserver

5. Visit
   - http://127.0.0.1:8000/ — front page (index.html)
   - http://127.0.0.1:8000/admin/ — Django admin

## Contact endpoint (API)
The contact form in the front-end sends JSON to `/contact/`. Example curl request:



Successful response:
{
  "status": "success",
  "message": "Thank you for your message! We will get back to you soon."
}

Note: The front-end sends a CSRF token header for browser forms; the view uses JSON parsing and returns JsonResponse.

## Configuration & security notes
- The project currently contains a hard-coded SECRET_KEY in FlowTeam/settings.py. Replace it with an environment-provided secret in production.
- DEBUG is set to True in settings.py — set DEBUG = False and configure ALLOWED_HOSTS before deploying.
- Database: default sqlite (db.sqlite3). For production, switch to Postgres/MySQL and update DATABASES.
- Static files: STATICFILES_DIRS points at `assest/`. In production, run collectstatic and serve static files from a CDN or web server.
- Media files: MEDIA_ROOT is `media/` — ensure proper storage and access controls for uploaded files.

## Customize content
- Team text and banner content live in FlowTeam/views.py (TEAM dict). Update this dict to change the displayed team name, members, mission, and CTAs.
- Projects, skills, certificates, and teaches are managed via the Django admin (projects_app.models) or by creating fixtures/seed data.

## Suggested improvements / TODOs
- Add a requirements.txt or Pipfile for reproducible environments.
- Move SECRET_KEY and other sensitive settings into environment variables (use django-environ or python-dotenv).
- Add tests (there's an empty projects_app/tests.py).
- Add a proper README license and contributing guide.
- Add automated CI (GitHub Actions) to run linters and tests.
- Add static/media handling for production (WhiteNoise or served via webserver / object storage).

## Contributing
If you'd like to contribute:
- Create an issue describing the change.
- Open a PR with small, focused commits.
- Add tests where appropriate and update requirements.

## License
No license file is included in the repo. Add a LICENSE to make the project's licensing explicit.

---

If you want, I can:
- Draft a requirements.txt for this project (with pinned Django version and useful extras).
- Create a small .env-backed settings pattern to remove the hard-coded SECRET_KEY.
- Generate a LICENSE or CONTRIBUTING template.
