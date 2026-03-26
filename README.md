# Resume Uploader - Django Web Application

A Django-based web application for managing job applications and resumes. This application allows users to upload their resumes with personal information and view candidate details.

## Features

- **Resume Upload Form**: Submit job applications with personal details, profile image, and resume files
- **Candidate List View**: Browse all submitted job applications with search and filtering
- **Candidate Detail View**: View detailed information of individual candidates including calculated age
- **File Validation**: Automatic validation for resume files (DOC, DOCX, PDF) and profile images (max 2MB)
- **Admin Dashboard**: Django admin interface for managing candidates

## Requirements

- Python 3.10+
- Django 6.0.1
- SQLite3 (default database)

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd resumeuploader
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install django
```

### 4. Run Database Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser (Optional - For Admin Access)

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## Project Structure

```
resumeuploader/
├── db.sqlite3              # SQLite database file
├── manage.py               # Django management script
├── media/                  # User uploaded files
│   ├── profiles/           # Profile images
│   └── resumes/            # Resume documents
├── myapp/                  # Main application
│   ├── admin.py            # Django admin configuration
│   ├── apps.py             # App configuration
│   ├── choices.py          # State and city choices
│   ├── forms.py            # Form definitions
│   ├── models.py           # Database models
│   ├── validators.py      # Custom validators
│   ├── views.py            # View functions
│   ├── urls.py              # URL routing
│   ├── migrations/         # Database migrations
│   └── templates/          # HTML templates
│       └── myapp/
│           ├── resume_upload.html
│           ├── candidate_list.html
│           └── candidate_detail.html
└── resumeuploader/          # Django project settings
    ├── settings.py
    ├── urls.py
    ├── wsgi.py
    └── asgi.py
```

## URL Endpoints

| URL | View | Description |
|-----|------|-------------|
| `/upload/` | `resume_upload` | Upload new resume/application |
| `/candidates/` | `candidate_list` | View all candidates |
| `/candidate/<pk>/` | `candidate_detail` | View candidate details |

## Admin Interface

Access the Django admin at `http://127.0.0.1:8000/admin/` to:

- View all submitted candidates
- Search candidates by name or email
- Filter candidates by state
- Edit or delete candidate records

## Data Model

### Resume Model

| Field | Type | Description |
|-------|------|-------------|
| `name` | CharField(100) | Candidate's full name |
| `date_of_birth` | DateField | Date of birth |
| `email` | EmailField | Contact email (indexed) |
| `locality` | CharField(150) | Locality/Address |
| `city` | CharField(100) | City name |
| `state` | CharField(50) | State selection |
| `job_preference_city` | CharField(200) | Preferred job cities |
| `profile_image` | ImageField | Profile photo (max 2MB) |
| `resume` | FileField | Resume file (DOC/DOCX/PDF) |
| `created_at` | DateTimeField | Submission timestamp |

## File Validations

### Resume Files
- Allowed formats: `.doc`, `.docx`, `.pdf`
- Validation handled by [`validate_doc_type()`](myapp/validators.py:3)

### Profile Images
- Maximum size: 2MB
- Validation handled by [`validate_image()`](myapp/validators.py:7)

## State & City Options

### States
- Punjab
- Sindh
- Balochistan
- KPK
- Gilgit Baltistan
- Islamabad
- Azad Kashmir

### Cities
- Islamabad
- Lahore
- Karachi
- Faisalabad
- Rawalpindi
- Multan

## Media Files Configuration

User-uploaded files are stored in the `media/` directory:

- **Profile Images**: `media/profiles/`
- **Resumes**: `media/resumes/`

These paths are configured in [`settings.py`](resumeuploader/settings.py:125):

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

## Technologies Used

- **Backend**: Django 6.0.1
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, Bootstrap (via templates)
- **File Handling**: Django FileField & ImageField
- **Form Validation**: Django Forms with custom validators

## License

This project is open source and available for educational purposes.
