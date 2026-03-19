# MilPortal - Ready to Run (SQLite, Tailwind)

This archive contains a Django project skeleton configured for SQLite and Tailwind (via CDN).
**Note**: In this environment I could not run Django migrations to build a sqlite DB for you, so this package is 'ready-to-run' but you must run a small setup locally.

Quick start (on your machine):

1. Create and activate virtualenv:
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate

2. Install requirements:
   pip install -r requirements.txt

3. Apply migrations and create DB:
   python manage.py migrate

4. Create a superuser:
   python manage.py createsuperuser

5. (Optional) Load sample data:
   python manage.py loaddata inventory/fixtures/sample_equipment.json

6. Run the dev server:
   python manage.py runserver

Files of interest:
- inventory/fixtures/sample_equipment.json — sample Indian equipment entries
- static/images/placeholder.jpg — placeholder image; replace with license-safe images in same folder
- templates/ — all HTML templates (Tailwind CSS used via CDN)
