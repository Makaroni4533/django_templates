
# Django контрольная работа — варианты 1, 2 и 5

В репозитории три независимых Django-проекта. Каждый вариант запускается отдельно.

## Требования
- Python 3.10+
- Django 5.2

## Быстрый запуск любого варианта
Перейдите в папку нужного варианта, создайте виртуальное окружение и установите зависимости:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте адрес, указанный в описании варианта. Для входа в админку создайте администратора:
`python manage.py createsuperuser`

Подробные инструкции и ответы на вопросы защиты находятся в README внутри каждой папки.
