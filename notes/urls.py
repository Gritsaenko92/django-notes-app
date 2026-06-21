from django.urls import path
from .views import hello_notes

urlpatterns = [
    # Маршрут всередині самого застосунку notes
    path('', hello_notes, name='hello_notes'),
]