from django.contrib.auth.hashers import make_password
from django.utils import timezone

READONLY_GROUP = "readonly"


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


def load_reviewer(apps, schema_editor):
    User = apps.get_model("auth", "User")
    Group = apps.get_model("auth", "Group")
    group, _created = Group.objects.get_or_create(name=READONLY_GROUP)
    user = User.objects.filter(username="reviewer").first()
    if user is None:
        user = User.objects.create(
            username="reviewer",
            password=make_password("readonly"),
            is_staff=True,
            is_active=True,
            is_superuser=False,
            date_joined=timezone.now(),
        )
    user.groups.add(group)
