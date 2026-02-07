from django.urls import path
from . import views

urlpatterns=[
    path("<int:plan_id>/",
views.shopping_list_views,
name="shopping_list"),
]
