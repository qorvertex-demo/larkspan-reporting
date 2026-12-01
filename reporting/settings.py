"""Django settings for reporting, the finance team's sales reports.

It reads the storefront's database and owns nothing in it but its own
`reporting` schema (saved report runs). Read-only login for everything else.
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-not-a-secret")
DEBUG = os.environ.get("DJANGO_DEBUG", "") == "1"
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "reporting.larkspan.internal").split(",")

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.auth",
    "sales",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "reporting.urls"
WSGI_APPLICATION = "reporting.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "HOST": os.environ.get("REPORTING_DB_HOST", "commerce-db"),
        "NAME": os.environ.get("REPORTING_DB_NAME", "larkspan"),
        "USER": os.environ.get("REPORTING_DB_USER", "reporting"),
        "PASSWORD": os.environ.get("REPORTING_DB_PASSWORD", ""),
        # The storefront's tables live in two schemas owned by other teams:
        # commerce (commerce-db) and payments (payment-service). Our own tables
        # go in `reporting`, first on the path so migrations land there.
        "OPTIONS": {"options": "-c search_path=reporting,commerce,payments"},
    }
}

USE_TZ = True
TIME_ZONE = "UTC"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
