from django.db import models

class Book(models.Model):
    title = models.CharField(
        max_length=155,
        verbose_name="Заголовок"
    )
    author = models.CharField(
        max_length=100,
        verbose_name="Автор"
    )
    release_date = models.DateField(
        verbose_name="Дата выхода"
    )

    def __str__(self):
        return f"{self.title} - {self.author}"

    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"
