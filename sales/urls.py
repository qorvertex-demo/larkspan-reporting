from django.urls import path

from . import views

urlpatterns = [
    path("revenue/<int:year>/<int:month>/", views.revenue),
    path("best-sellers/<int:year>/<int:month>/", views.best_sellers),
    path("unpaid/", views.unpaid),
    path("status/", views.status_counts),
]
