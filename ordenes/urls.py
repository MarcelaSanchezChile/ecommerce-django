from django.urls import path
from .views import confirmar_compra

urlpatterns = [
    path('confirmar/', confirmar_compra, name='confirmar_compra'),
]