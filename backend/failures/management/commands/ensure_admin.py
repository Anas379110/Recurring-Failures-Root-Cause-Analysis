import os
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    def handle(self, *a, **o):
        pw = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
        if not pw:
            self.stdout.write("no admin password set; skipped")
            return
        U = get_user_model()
        u, _ = U.objects.get_or_create(username="admin", defaults={"is_staff": True, "is_superuser": True})
        u.is_staff = u.is_superuser = True
        u.set_password(pw)
        u.save()
        self.stdout.write("admin ready")
