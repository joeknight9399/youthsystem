from pathlib import Path
import os
BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'replace-this-with-a-secure-key'
DEBUG = True
ALLOWED_HOSTS = [
    "youth-system-management-production.up.railway.app",
    "localhost",
    "127.0.0.1"
]


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.admin',

    'users',
    'members',
    'roles',
    'events',
    'contributions',
    'attendance',
    'dashboard',
    'jazzmin',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    "django.middleware.csrf.CsrfViewMiddleware",
]

ROOT_URLCONF = 'youth_system.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # <-- this line ensures Django finds dashboard.html
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


WSGI_APPLICATION = 'youth_system.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

LOGIN_URL= "/users/member-login/"
LOGIN_REDIRECT_URL = "/members/dashboard/"

CSRF_TRUSTED_ORIGINS = [
    "https://youth-system-management-production.up.railway.app"
    
]

# Jazzmin settings
JAZZMIN_SETTINGS = {
    "site_title": "Youth System Admin",
    "site_header": " Ndaro-ini Youth System Management",
    "site_brand": "Youth Admin",
    "welcome_sign": "Welcome to the Youth System Admin",
    "copyright": "Youth System © 2026",
    "search_model": ["members.Member", "users.User"],

    # Sidebar
    "show_sidebar": True,
    "navigation_expanded": True,

    # Icons (FontAwesome)
    "icons": {
        "auth": "fas fa-users-cog",
        "members.Member": "fas fa-user",
        "users.User": "fas fa-user-shield",
        "events.Event": "fas fa-calendar-alt",
        "contributions.Contribution": "fas fa-donate",
        "attendance.Attendance": "fas fa-check-circle",
        "roles.Role": "fas fa-id-badge",
    },

    # UI tweaks
    "theme": "cosmo",  # Bootstrap theme (cosmo, flatly, lumen, etc.)
    "dark_mode_theme": "darkly",
}





