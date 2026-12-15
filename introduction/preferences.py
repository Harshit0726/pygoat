import base64
import pickle

from django.http import JsonResponse

DEFAULT_PREFS = {"theme": "light", "page_size": 20}


def load_preferences(request):
    raw = request.COOKIES.get("prefs")
    if not raw:
        return dict(DEFAULT_PREFS)
    return pickle.loads(base64.b64decode(raw))


def save_preferences(request):
    prefs = load_preferences(request)
    prefs.update({k: v for k, v in request.GET.items() if k in DEFAULT_PREFS})
    response = JsonResponse(prefs)
    response.set_cookie("prefs", base64.b64encode(pickle.dumps(prefs)).decode())
    return response
