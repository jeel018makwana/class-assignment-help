from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("pricing/", views.pricing, name="pricing"),
    path("faqs/", views.faqs, name="faqs"),
]