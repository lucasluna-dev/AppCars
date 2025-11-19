from django.db import models


class Brand(models.Model):
    id = models.AutoField(primary_key=True) 
    name = models.CharField(max_length=200)
    
    def __str__(self):
        return self.name
    
class Car(models.Model):
    id = models.AutoField(primary_key=True)
    model = models.CharField(max_length=200)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name='car_brand')
    factory_year = models.IntegerField(blank=True, null=True)
    model_year = models.IntegerField(blank=True, null=True)
    plate = models.CharField(max_length=10, blank=True, null=True)
    value = models.FloatField(blank=True, null=True)
    photo = models.ImageField(upload_to='cars/', blank=True, null=True)
    
    # É preciso instalar a biblioteca pillow para trabalhar com imagens.
    # Para imagem é preciso também passar o MEDIA_ROOT, MEDIA_URL no arquivo settings
    # Para imagem também é preciso passar uma url para a imagem no arquivo de url da app principal.
    # tambem é preciso importar em urls, from django.conf import settings e from django.conf.urls.static import static

    
    
    
    def __str__(self):
        return self.model
