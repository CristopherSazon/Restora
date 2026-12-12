from apps.tables.models import Table

SESSION_KEY = "table_token"


def table_from_session(request):
    token = request.session.get(SESSION_KEY)
    if not token:
        return None
    return Table.objects.filter(token=token).first()


def remember_table(request, table):
    request.session[SESSION_KEY] = table.token
