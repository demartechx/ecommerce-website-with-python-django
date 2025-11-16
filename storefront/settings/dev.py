from .common import *


DEBUG = True
SECRET_KEY = "django-insecure-4eu-3r6+e8v9-(99u677ls8aye-s2sp*%x7cam^-p#t_zre9pl"

MIDDLEWARE += ["silk.middleware.SilkyMiddleware"]


DATABASES = {
    "default": {
        # "ENGINE": "django.db.backends.sqlite3",
        # "NAME": BASE_DIR / "db.sqlite3",
        "ENGINE": "django.db.backends.mysql",
        "NAME": "storefront3",
        "HOST": "localhost",
        "USER": "root",
        "PASSWORD": "Martex123$"
    }
}