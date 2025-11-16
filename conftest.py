import pytest
import django
from django.conf import settings

# Ensure Django is only set up once
# This prevents the "populate() isn't reentrant" error
if not settings.configured:
    django.setup()

