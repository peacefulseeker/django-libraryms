from core.conf.environ import env

DATABASES = {
    "default": env.db(),
}

if DATABASES["default"]["ENGINE"] == "django.db.backends.postgresql":
    # Fail fast when the DB is down instead of hanging until gunicorn kills the worker (30s).
    DATABASES["default"].setdefault("OPTIONS", {}).setdefault("connect_timeout", 5)

# Default primary key field type
# https://docs.djangoproject.com/en/5.0/ref/settings/#default-auto-field
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
