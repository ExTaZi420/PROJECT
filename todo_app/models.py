from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=200, help_text='Название Задачи')
    created_at = models.DateTimeField(auto_now_add=True, help_text='Дата Создания')
    completed = models.BooleanField(default=False, help_text='Выполнено')

    def __str__(self):
        return self.title