# Little Lemon Restaurant

Django + Django REST Framework application for the Coursera Back-End Developer Capstone peer-review requirements.

## Features
- Django-served HTML pages (home, menu, table booking, registration, login).
- MySQL database configuration through environment variables.
- Menu API and table-booking API.
- Django session authentication and registration.
- Unit tests for models, pages, APIs and authentication.
- REST endpoints compatible with Insomnia.

## Setup

1. Install Python 3.10+ and MySQL Server. Create a database:
   ```sql
   CREATE DATABASE littlelemon CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # macOS/Linux:
   source .venv/bin/activate
   ```
3. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
   On Windows, if `mysqlclient` fails to install, use a compatible MySQL development setup or install the package wheel matching your Python version.
4. Copy `.env.example` to `.env` and enter your local MySQL credentials.
5. Run migrations and start the server:
   ```bash
   python manage.py makemigrations restaurant
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
6. Visit `http://127.0.0.1:8000/`.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/menu/` | List menu items |
| POST | `/api/menu/` | Create menu item (authenticated) |
| GET | `/api/menu/<id>/` | Retrieve menu item |
| PUT/PATCH | `/api/menu/<id>/` | Update menu item (authenticated) |
| DELETE | `/api/menu/<id>/` | Delete menu item (authenticated) |
| GET | `/api/bookings/` | List current user's bookings (staff see all) |
| POST | `/api/bookings/` | Create a booking |
| GET | `/api/bookings/<id>/` | Retrieve booking |
| PUT/PATCH/DELETE | `/api/bookings/<id>/` | Manage booking (owner or staff) |
| POST | `/api/register/` | Register account |
| GET | `/api/me/` | Current authenticated user |

The browsable API and Insomnia both work. In Insomnia, choose **Basic Auth** and enter a Django username and password for authenticated endpoints. For browser requests, Django session authentication is enabled. Registration JSON example:
```json
{"username":"monika","email":"monika@example.com","password":"StrongPass123"}
```
Menu JSON example:
```json
{"title":"Greek Salad","price":"12.50","inventory":20}
```
Booking JSON example:
```json
{"first_name":"Monika","reservation_date":"2027-01-15T19:00:00Z","no_of_guests":2,"comments":"Window seat"}
```

## Tests
```bash
python manage.py test
```

## GitHub
From this project directory:
```bash
git init
git add .
git commit -m "Build Little Lemon Django capstone"
git branch -M main
git remote add origin https://github.com/madhavan128/LittleLemon.git
git push -u origin main
```
If Git says the remote already exists, use:
`git remote set-url origin https://github.com/madhavan128/LittleLemon.git`
