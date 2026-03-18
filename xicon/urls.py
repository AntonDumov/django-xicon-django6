# django-xicon
# tests/urls.py


from django.urls import re_path
from django.urls.resolvers import URLPattern, URLResolver

from xicon.views import android_chrome_manifest, msapplication_browserconfig

__all__: list[str] = ["urlpatterns"]


# django-xicon urls
urlpatterns: list[URLPattern | URLResolver] = [
    re_path(
        r"^manifest\.json$", android_chrome_manifest, name="android-chrome-manifest"
    ),  # android chrome manifest.json
    re_path(
        r"^browserconfig\.xml$",
        msapplication_browserconfig,
        name="msapplication-browserconfig",
    ),  # microsoft application browserconfig.xml
]
