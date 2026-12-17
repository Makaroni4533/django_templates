# Вариант 2 — Библиотека

Реализована модель `Book`: название, автор, год издания, доступность. Страницы `/books/`, `/books/available/`, `/books/new/` используют Django ORM и сортировку по названию. Админка содержит поиск по названию и автору, фильтры по доступности и году.

## Запуск
```bash
python -m venv .venv
# активируйте окружение
pip install -r requirements.txt
python manage.py makemigrations books
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
В админке `/admin/` добавьте не менее пяти книг.

## Ответы для защиты
1. ORM (Object-Relational Mapping) позволяет работать с таблицами БД через Python-модели и QuerySet.
2. `all()` возвращает все записи; `filter()` возвращает записи, удовлетворяющие условиям.
3. Для условия «больше или равно» используется lookup `поле__gte=значение`, например `publication_year__gte=2020`.
4. Для сортировки используется `order_by("title")`; обратный порядок — `order_by("-title")`.
5. Регистрация модели в админке позволяет просматривать и редактировать записи через интерфейс Django Admin.
6. `search_fields` задаёт поля, по которым админка выполняет текстовый поиск.
