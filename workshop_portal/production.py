import os
from pathlib import Path

from .settings import *

DEBUG = False
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]

domain = os.environ["RENDER_EXTERNAL_HOSTNAME"]
ALLOWED_HOSTS = [domain]
CSRF_TRUSTED_ORIGINS = ["https://" + domain]

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

DATABASES["default"]["NAME"] = Path("/data/db.sqlite3")

MEDIA_URL = "/media/"
MEDIA_ROOT = Path("/data/media")

STATIC_URL = "/static/"
STATIC_ROOT = Path("/app/staticfiles")
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
        },
    },
    "loggers": {
        "django.request": {
            "handlers": ["console"],
            "level": "ERROR",
            "propagate": False,
        },
    },
}