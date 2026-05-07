from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="penvalai_home"),
    path("articles/", views.article_list, name="article_list"),
    path("about/", views.about, name="about"),
    path("<slug:slug>/", views.article_detail, name="article_detail"),
]