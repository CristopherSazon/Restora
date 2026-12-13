from django.db import transaction

from apps.tables.models import Table

SESSION_KEY = "table_token"
ACCEPTING = {Table.Status.READY, Table.Status.OCCUPIED}


def table_from_session(request):
    token = request.session.get(SESSION_KEY)
    if not token:
        return None
    return Table.objects.filter(token=token).first()


def remember_table(request, table):
    request.session[SESSION_KEY] = table.token
    if table.status == Table.Status.READY:
        table.status = Table.Status.OCCUPIED
        table.save(update_fields=["status"])


def forget_table(request):
    request.session.pop(SESSION_KEY, None)


def guest_can_order(request, table):
    if request.user.is_authenticated and request.user.is_staff:
        return False
    if table.status not in ACCEPTING or table.submitted_order() is not None:
        return False
    if not request.session.session_key:
        request.session.save()
    key = request.session.session_key
    with transaction.atomic():
        locked = Table.objects.select_for_update().get(pk=table.pk)
        if locked.ordering_key == key:
            return True
        if locked.ordering_key:
            return False
        locked.ordering_key = key
        locked.save(update_fields=["ordering_key"])
        return True
