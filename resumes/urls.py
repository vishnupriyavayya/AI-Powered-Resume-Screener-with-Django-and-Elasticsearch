from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_resume, name='upload'),
    path('search/', views.search_view, name='search'),
]

