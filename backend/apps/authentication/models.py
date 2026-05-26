import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models
from .managers import CustomUserManager

class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)  # UUID [9, 10]

    class TipoUsuario(models.TextChoices):
        CLIENTE = 'CLIENTE', 'Cliente'
        PROFISSIONAL = 'PROFISSIONAL', 'Profissional'
        GERENTE = 'GERENTE', 'Gerente'
        ADMINISTRADOR = 'ADMINISTRADOR', 'Administrador'

    username = None
    nome = models.CharField(max_length=150)
    email = models.EmailField('Endereço de e-mail', unique=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)
    foto_perfil = models.ImageField(upload_to='perfis/', blank=True, null=True)
    tipo_usuario = models.CharField(
        max_length=20,
        choices=TipoUsuario.choices,
        default=TipoUsuario.CLIENTE
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nome']
    objects = CustomUserManager()