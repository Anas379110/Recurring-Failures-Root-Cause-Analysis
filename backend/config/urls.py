from django.contrib import admin
from django.urls import path
from failures import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.dashboard),
    path("api/stats/", views.api_stats),
    path("health/", views.health),
]
