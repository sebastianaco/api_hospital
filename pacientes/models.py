from django.db import models

class pacientes(models.Model):
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=12, unique=True)
    diagnostico = models.TextField()

    def __str__(self):
        return self.nombre
