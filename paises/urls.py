from django.urls import path
from .views import buscar_pais

urlpatterns = [
    path('', buscar_pais, name='buscar_pais'),
]