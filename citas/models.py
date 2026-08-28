from django.db import models

# Create your models here.
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.nombre
    

class Servicio(models.Model):
    nombre = models.CharField(max_length=80)
    precio = models.IntegerField()
    duracion_min = models.IntegerField(default=30)

    def __str__(self):
        return self.nombre
    
class Cita(models.Model):
    cliente = models.ForeignKey(
        Cliente, on_delete=models.PROTECT,
        related_name="Citas")
    servicio = models.ForeignKey(
        Servicio, on_delete=models.PROTECT,
        related_name="Citas")
    fecha = models.DateTimeField(auto_now_add=True)
    Estado_CHOICES = [
        ('pendiente','Pendiente')
    ]
    estado = models.CharField(max_length=20)
