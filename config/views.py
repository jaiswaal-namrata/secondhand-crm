from django.conf import settings
from django.http import FileResponse


def frontend_file(request, filename):
    frontend_file = (settings.BASE_DIR / filename).open("rb")
    return FileResponse(frontend_file, content_type="text/html")


def home(request):
    return frontend_file(request, "index.html")
