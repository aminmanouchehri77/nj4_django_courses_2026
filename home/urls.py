
from django.urls import path
from . import views

urlpatterns = [
    path('credits/', views.credits,name="credits"),
    path("version/", views.version,name="version"),
    path('about/',views.about,name="about"),
    path("",views.home_view,name="home"),
    path("home",views.home2_view,name="home2")
]
