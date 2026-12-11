from django.contrib.auth.hashers import make_password
from django.utils import timezone


def load_staff(apps, schema_editor):
    User = apps.get_model("auth", "User")
    if User.objects.filter(username="staff").exists():
        return
    User.objects.create(
        username="staff",
        password=make_password("restora"),
        is_staff=True,
        is_active=True,
        is_superuser=False,
        date_joined=timezone.now(),
    )
