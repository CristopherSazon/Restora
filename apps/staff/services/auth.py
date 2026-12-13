from django.contrib.auth import authenticate

from apps.staff.seed import READONLY_GROUP


def can_change_board(user):
    return not user.groups.filter(name=READONLY_GROUP).exists()


def staff_for_login(request, username, password):
    user = authenticate(request, username=username, password=password)
    if user is None or not user.is_staff:
        return None
    return user
