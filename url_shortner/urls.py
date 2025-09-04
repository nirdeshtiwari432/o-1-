from django.contrib import admin
from django.urls import include, path
from url_shortner import views
urlpatterns = [
    path("hello",views.hello),
    path("",views.homePage)
]