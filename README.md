# Django Resume Builder

A web application to create and download professional resumes/CVs.  
Users can register, create multiple resumes, choose from different templates, and export them as PDFs. Built with Django and `xhtml2pdf` for PDF generation.

---

## Features

- User authentication (signup, login, logout)
- Dashboard to manage resumes
- Create and edit resumes
- Multiple resume templates
- Download resumes as PDF (via `xhtml2pdf`)
- Fully Django template-based frontend (no heavy JS frameworks)

---

## Requirements

- Python 3.12+
- Django 5+
- xhtml2pdf

---

## Installation

1. Clone the repository:

```bash
git clone <repo_url>
cd resume_builder


##Create a virtual environment:

python -m venv resume-env
source resume-env/bin/activate   # Linux/Mac
resume-env\Scripts\activate      # Windows


## Install dependencies:

pip install -r requirements.txt


## Apply migrations:

python manage.py makemigrations
python manage.py migrate


##Create a superuser (optional, for admin access):

python manage.py createsuperuser


##Run the development server:

python manage.py runserver


##Open in your browser:

http://127.0.0.1:8000/


##Folder Structure

resume_builder/
├── resumes/
│   ├── templates/
│   │   └── resumes/
│   │       ├── create_resume.html
│   │       ├── dashboard.html
│   │       ├── home.html
│   │       └── templates_collection/
│   │           ├── template1.html
│   │           ├── template2.html
│   │           └── ...
│   ├── forms.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── resume_builder/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
└── requirements.txt




