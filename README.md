# ShopZone — Django E-Commerce Application

A fully functional multi-category e-commerce web application built with Django 5 and Bootstrap 5.

## Features

- **Product Catalog** — Browse products by category, search, and sort by price
- **Product Detail Pages** — Full descriptions, pricing, stock info, and customer reviews
- **Shopping Cart** — Session-based cart with quantity management, persistent across pages
- **Checkout** — Shipping form with order summary, auto-fills from profile
- **Order Management** — Order history, order detail/confirmation pages
- **User Accounts** — Registration, login/logout, profile management
- **Admin Dashboard** — Full Django admin with inline order items, list filters, search
- **Stock Management** — Stock decreases automatically after successful orders
- **Responsive Design** — Bootstrap 5 with mobile-friendly layout
- **Flash Messages** — User feedback via Django messages framework

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11+, Django 5.x |
| Database | SQLite (default) |
| Frontend | Bootstrap 5 CDN, Font Awesome, Vanilla JS |
| Forms | django-crispy-forms + crispy-bootstrap5 |
| Images | Pillow |

## Project Structure

```
shopzone_project/
├── shopzone/           # Django project config
├── accounts/           # User registration, login, profile
├── products/           # Categories, products, reviews
├── cart/               # Session-based cart
├── orders/             # Checkout, order history
├── templates/          # All HTML templates
├── static/css/         # Custom CSS
└── media/              # Uploaded images (auto-created)
```

## Installation

```bash
# 1. Create and activate a virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
# source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations
python manage.py makemigrations
python manage.py migrate

# 4. Create an admin superuser
python manage.py createsuperuser

# 5. Seed the database with sample data
python manage.py seed_data

# 6. Start the development server
python manage.py runserver
```

## Test URLs

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/ | Home page |
| http://127.0.0.1:8000/products/ | All products |
| http://127.0.0.1:8000/products/?q=laptop | Search products |
| http://127.0.0.1:8000/products/?category=electronics | Filter by category |
| http://127.0.0.1:8000/category/electronics/ | Electronics category page |
| http://127.0.0.1:8000/cart/ | Shopping cart |
| http://127.0.0.1:8000/orders/checkout/ | Checkout (login required) |
| http://127.0.0.1:8000/orders/my-orders/ | Order history (login required) |
| http://127.0.0.1:8000/accounts/register/ | Register |
| http://127.0.0.1:8000/accounts/login/ | Login |
| http://127.0.0.1:8000/accounts/profile/ | Profile (login required) |
| http://127.0.0.1:8000/admin/ | Django admin |

## Admin Credentials

Create your superuser with `python manage.py createsuperuser` during setup.
The admin panel is at http://127.0.0.1:8000/admin/

## Design Decisions

- **Session cart**: No database model needed for cart — simpler, faster, no auth required to add items
- **Signals**: User Profile is auto-created on User registration via Django signals
- **Context processor**: Cart count injected into every template automatically
- **Stock control**: Product stock decreases and `available` flips to False when stock hits 0
- **Placeholder images**: Products without uploaded images use `picsum.photos` for realistic demo look

## Screenshots

*(Add screenshots here after running the app)*
