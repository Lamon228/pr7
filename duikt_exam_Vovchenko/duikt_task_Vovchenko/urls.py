from django.urls import path
from . import views

urlpatterns = [
    path("install/", views.install_demo),
    path("duikt_page_Vovchenko/", views.show_cars),
]
