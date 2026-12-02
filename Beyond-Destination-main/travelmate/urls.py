from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from core import views as core_views

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("media/<path:filepath>", core_views.serve_media, name="serve_media"),
    path("", include("core.urls")),
]
