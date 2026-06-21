from django.shortcuts import render

def notes_index(request):
    # Наші тестові дані (список словників із нотатками)
    test_notes = [
        {
            'title': 'Купити продукти',
            'content': 'Молоко, хліб, сир, овочі.',
            'created_at': '21.06.2026'
        },
        {
            'title': 'Налаштувати Django',
            'content': 'Розібратися зі статичними файлами та шаблонами.',
            'created_at': '21.06.2026'
        },
        {
            'title': 'Почитати про Git',
            'content': 'Повторити команди commit, push, .gitignore.',
            'created_at': '20.06.2026'
        }
    ]
    
    # Передаємо дані у шаблон через словник контексту
    context = {
        'notes': test_notes
    }
    
    return render(request, 'notes/index.html', context)