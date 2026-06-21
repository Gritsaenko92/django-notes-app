from django.urls import path
# Імпортуємо нову назву функції
from .views import notes_index

urlpatterns = [
    # Замість hello_notes підставляємо notes_index
    path('', notes_index, name='notes_index'),
]