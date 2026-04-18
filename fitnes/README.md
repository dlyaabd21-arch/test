# ФитнесЦентр - Django

## Запуск

```
pip install django
python manage.py migrate
python manage.py runserver
```

Открыть: http://127.0.0.1:8000/

## Создать администратора через shell

```
python manage.py shell
```
```python
from fitnes.models import Client
Client.objects.create(last_name='Иванов', first_name='Иван', phone='+79001234567', password='admin123', birth_date='1990-01-01', gender='М', is_admin=True)
```

## Структура

- `fitnes/settings.py` — настройки
- `fitnes/urls.py` — маршруты
- `fitnes/models.py` — модель Client
- `fitnes/views.py` — вся логика
- `templates/` — шаблоны

## Функционал

- Регистрация и вход по телефону/паролю (сессии)
- Список клиентов: Фамилия, Имя, Телефон, Дата рождения, Пол, Скидка
- Поиск по фамилии (без учёта регистра)
- Фильтрация по полу (выпадающий список)
- Сортировка по имени А→Я
- Администратор может добавлять и удалять клиентов
