from django.conf.urls import include
from django.urls import path
from django.contrib import admin
from django.conf import settings
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)

urlpatterns = [
    # YOUR PATTERNS
    path(
        r"{}api/schema/".format(settings.URI_PREFIX),
        SpectacularAPIView.as_view(),
        name="schema",
    ),
    # Optional UI:
    path(
        r"{}api/schema/swagger-ui/".format(settings.URI_PREFIX),
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        r"{}api/schema/redoc/".format(settings.URI_PREFIX),
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
]

urlpatterns += [
    path(r"{}admin/".format(settings.URI_PREFIX), admin.site.urls),
    path(r"{}".format(settings.URI_PREFIX), include("solid_backend.urls")),
]
