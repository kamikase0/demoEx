from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    ci_cliente = models.CharField(max_length=20, unique=True)
    celular_cliente = models.CharField(max_length=20, default='000-0000000')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Cotizacion(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    monto_bolivianos = models.DecimalField(max_digits=10, decimal_places=2)
    monto_usdt = models.DecimalField(max_digits=10, decimal_places=2)
    tasa_final = models.DecimalField(max_digits=10, decimal_places=2)
    estado = models.CharField(max_length=20)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)


class ConfiguracionGeneral(models.Model):
    porcentaje_ganancia_default = models.DecimalField(max_digits=5, decimal_places=2)
    usar_tasa_manual = models.BooleanField(default=False)
    tasa_manual = models.DecimalField(max_digits=10, decimal_places=4)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
