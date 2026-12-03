from django.db import models


class Advertisement(models.Model):
    title = models.CharField('Заголовок', max_length=100)
    text = models.TextField('Текст')
    phone = models.CharField('Контактный телефон', max_length=30)
    is_active = models.BooleanField('Активно', default=True)

    def __str__(self):
        return self.title
