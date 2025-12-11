from django.db import models

# Create your models here.



class Talaba(models.Model):
    GENDER_CHOICES = [
        ('Erkak', 'Erkak'),
        ('Ayol', 'Ayol'),
    ]
    ism = models.CharField(max_length=100)
    tugilgan_sana = models.DateField()
    telefon = models.CharField(max_length=20)
    image = models.ImageField()

    def __str__(self):
        return f"{self.ism}"



class Teg(models.Model):
    nomi = models.CharField(max_length=50)

    def __str__(self):
        return self.nomi



class Aloqa(models.Model):
    talaba = models.ForeignKey(Talaba, on_delete=models.CASCADE, related_name='aloqalar')
    ism = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    username = models.CharField(max_length=50, blank=True, null=True)
    manzil = models.TextField(blank=True, null=True)
    pasport_seriyasi = models.CharField(max_length=20, blank=True, null=True)
    external_id = models.CharField(max_length=50, blank=True, null=True)
    teglar = models.ManyToManyField(Teg, blank=True, related_name='aloqalar')

    def __str__(self):
        return f"{self.ism} - {self.telefon}"