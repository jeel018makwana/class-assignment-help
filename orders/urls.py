from django.urls import path
from . import views

urlpatterns = [
    path("", views.my_orders, name="my_orders"),
    path("new/", views.submit_order, name="submit_order"),
]