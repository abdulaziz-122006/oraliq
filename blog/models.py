from django.db import models


class Category(models.Model):
    """Rukn — maqolalarni guruhlash uchun."""
    name = models.CharField("Nomi", max_length=100)

    class Meta:
        verbose_name = "Rukn"
        verbose_name_plural = "Ruknlar"

    def __str__(self):
        return self.name


class Post(models.Model):
    """Maqola — loyihaning asosiy modeli (bazadagi jadval)."""
    # ForeignKey: har bir yozuv bitta "Rukn"ga tegishli bo'ladi
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Rukn")
    title = models.CharField("Sarlavha", max_length=200)
    author = models.CharField("Muallif", max_length=150)
    content = models.TextField("Matn", blank=True)
    views = models.IntegerField("Ko'rishlar soni", default=0)
    is_published = models.BooleanField("Chop etilganmi", default=False)
    created_at = models.DateTimeField("Qo'shilgan vaqt", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]  # eng yangilari birinchi chiqadi
        verbose_name = "Maqola"
        verbose_name_plural = "Maqolalar"

    def __str__(self):
        return self.title
