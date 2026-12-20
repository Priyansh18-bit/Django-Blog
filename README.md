# Django Blog

A blog/notes web app built with Django where users can sign up, log in, and
manage their own posts.

## Features
- User registration, login and logout
- Create, edit and delete posts (authors only)
- Public post list with pagination
- Permission checks enforced on the server
- Responsive UI with dark mode
- Automated tests

## Tech stack
Python, Django, SQLite, Bootstrap 5, custom CSS

## Run locally
```bash
git clone https://github.com/YOUR-USERNAME/django-blog.git
cd django-blog
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000

## Run tests
```bash
python manage.py test
```

## Screenshots
![Home page](screenshots/Home_page.png)
![Signup page](screenshots/Signup_Page.png)
![Post Details](screenshots/Post_Details.png)
![Pagination](screenshots/Pagination.png)