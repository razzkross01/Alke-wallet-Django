from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    """
    Modelo que representa a un cliente del sistema.
    """
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    num_cuenta = models.CharField(max_length=8, unique=True)
    correo = models.EmailField()
    telefono = models.CharField(max_length=12)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    class Meta:
        permissions = [
            ("view_reportes", "Puede ver reportes de clientes"),
        ]