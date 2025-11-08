from .base import *

DEBUG = True
ALLOWED_HOSTS = ["*"]


CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOWED_ORIGINS = []
CSRF_TRUSTED_ORIGINS = []


# LANGUAGE_CODE = "fa-ir"
# TIME_ZONE = "Asia/Tehran"


EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"


INSTALLED_APPS += ["debug_toolbar"]
MIDDLEWARE.insert(0, "debug_toolbar.middleware.DebugToolbarMiddleware")
INTERNAL_IPS = ["127.0.0.1"]
