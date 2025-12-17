# ShuleYetu

## Setup

1. Create and activate a virtualenv
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Run migrations:
   ```
   python manage.py migrate
   ```
4. Create a superuser:
   ```
   python manage.py createsuperuser
   ```
5. (Optional) Load sample data:
   ```
   python manage.py loaddata core/fixtures/sample_data.json
   ```
6. Run the server:
   ```
   python manage.py runserver
   ```

## Features
- Multi-tenant school communication
- Role-based access
- CRUD for all entities
- Mobile responsive (Bootstrap)
- Audit logs
- Notifications
