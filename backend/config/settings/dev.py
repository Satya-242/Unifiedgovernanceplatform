from .base import *

DEBUG = True

SECRET_KEY = env("DJANGO_SECRET_KEY", default="dev-secret-key-change-me")

ALLOWED_HOSTS = ["*"]

INSTALLED_APPS += []

REST_FRAMEWORK["DEFAULT_RENDERER_CLASSES"] += (
    "rest_framework.renderers.BrowsableAPIRenderer",
)

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
