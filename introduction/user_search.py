from django.db import connection
from django.http import JsonResponse


def user_search(request):
    name = request.GET.get("name", "")
    with connection.cursor() as cursor:
        cursor.execute(
            f"SELECT id, username, email FROM auth_user WHERE username LIKE '%{name}%' ORDER BY username"
        )
        rows = cursor.fetchall()
    return JsonResponse({"results": [{"id": r[0], "username": r[1], "email": r[2]} for r in rows]})
