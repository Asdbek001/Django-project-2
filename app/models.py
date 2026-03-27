from django.db import models

class Project(models.Model):
    # 'default' qismiga nima yozsangiz, o'sha matn "Noma'lum" o'rnida turadi
    title = models.CharField(max_length=200, verbose_name="Loyiha nomi", default="Mening yangi loyiham")
    owner_name = models.CharField(max_length=100, default="Noma'lum")
    short_info = models.CharField(max_length=255, verbose_name="Qisqa ma'lumot", null=True)
    image = models.ImageField(upload_to='portfolio_images/', verbose_name="Loyiha rasmi")

    def __str__(self):
        # Admin panelda ko'rinadigan qismi
        return f"{self.title}"