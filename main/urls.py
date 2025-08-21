from django.urls import path
from main.views import hello
from .views import home 

urlpatterns = [
    path ('', hello),
    path ('home/', home),
]