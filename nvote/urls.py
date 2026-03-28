from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    # API routes
    path("api/voting/", include("accounts.urls")),

    # Catch-all: serve React frontend (after npm run build)
    path("", TemplateView.as_view(template_name="index.html")),
    path("<path:path>", TemplateView.as_view(template_name="index.html")),
]