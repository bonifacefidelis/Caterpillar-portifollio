# Cat Field Service Engineer Portfolio — Django

A full multi-page Django portfolio for a Caterpillar heavy equipment field service engineer.

## Quick Start

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install django

# 3. Apply migrations
python manage.py migrate

# 4. Seed the database with all portfolio data
python manage.py seed_data

# 5. Create an admin user
python manage.py createsuperuser

# 6. Run the development server
python manage.py runserver
```

Then open **http://127.0.0.1:8000** in your browser.

## Pages

| URL | View | Description |
|-----|------|-------------|
| `/` | `home` | Hero, metrics dashboard, competency cards, experience timeline |
| `/diagnostics/` | `troubleshooting` | Filterable STAR method case studies (9 cases) |
| `/rebuilds/` | `rebuilds` | Tabbed spec sheets — Engines / Transmissions / Pumps |
| `/commissioning/` | `commissioning` | Project timelines with phase-by-phase detail |
| `/contact/` | `contact` | Django form → saves to DB, skills summary |
| `/admin/` | Django admin | Manage all content, view contact messages |

## Admin Panel

Log in at `/admin/` to:
- Add / edit / reorder diagnostic cases
- Update rebuild spec tables
- Add new commissioning projects
- Read contact form submissions

Default credentials after seeding: **admin / admin123** *(change in production)*

## Models

| Model | Purpose |
|-------|---------|
| `DiagnosticCase` | STAR method case studies with category filter |
| `RebuildSpec` | Spec tables with JSON key-value pairs |
| `CommissioningProject` | Phase-based timelines with stats |
| `ContactMessage` | Contact form submissions |

## Project Structure

```
catportfolio/
├── catportfolio/          # Django project config
│   ├── settings.py
│   └── urls.py
├── portfolio/             # Main app
│   ├── models.py          # 4 data models
│   ├── views.py           # 5 views
│   ├── forms.py           # ContactForm
│   ├── urls.py            # URL patterns
│   ├── admin.py           # Admin registration
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py   # Data seeder
│   ├── templatetags/
│   │   └── dict_extras.py     # Custom template filters
│   ├── templates/portfolio/
│   │   ├── base.html          # Shared nav + footer
│   │   ├── home.html
│   │   ├── troubleshooting.html
│   │   ├── rebuilds.html
│   │   ├── commissioning.html
│   │   └── contact.html
│   └── static/portfolio/css/
│       └── main.css           # Full design system
├── db.sqlite3
└── manage.py
```

## Deployment (Netlify / Render / Railway)

For production, set in `settings.py`:
```python
DEBUG = False
SECRET_KEY = os.environ['SECRET_KEY']
ALLOWED_HOSTS = ['yourdomain.com']
```

Add `whitenoise` for static files:
```bash
pip install whitenoise
```
