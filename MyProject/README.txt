AGRICULTURE EQUIPMENT SYSTEM (Django)

Project structure preserved:
MyProject/
  manage.py
  MyProject/
  MyApp/
  templates/
  db.sqlite3

Run on Windows:
1. Open terminal in the MyProject folder (the folder containing manage.py).
2. Install Django if needed:
   py -m pip install django
3. Apply database migrations:
   py manage.py migrate
4. Start the server:
   py manage.py runserver
5. Open http://127.0.0.1:8000/

Features:
- Register and login
- List equipment for sale, rent, or both
- Buy and rent buttons submit requests to equipment owners
- Owners can accept/reject requests
- Users can see their own requests and listings
- Django admin support for equipment and requests

To use Django admin:
py manage.py createsuperuser

This is a request-based marketplace demo. It records requests and owner decisions; it does not process real payments.
