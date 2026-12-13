from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.db import models
from django.utils.translation import gettext_lazy as _

class ErabiltzaileaManager(BaseUserManager):
    def create_user(self, emaila, izena, abizena, password=None, **extra_fields):
        if not emaila:
            raise ValueError('Erabiltzaileek email bat izan behar dute')
        emaila = self.normalize_email(emaila)
        erabiltzailea = self.model(emaila=emaila, izena=izena, abizena=abizena, **extra_fields)
        erabiltzailea.set_password(password)
        erabiltzailea.save(using=self._db)
        return erabiltzailea

    def create_superuser(self, emaila, izena, abizena, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser-ak is_staff=True izan behar du')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser-ak is_superuser=True izan behar du')

        return self.create_user(emaila, izena, abizena, password, **extra_fields)

class Erabiltzailea(AbstractBaseUser, PermissionsMixin):
    izena = models.CharField(max_length=100)
    abizena = models.CharField(max_length=100)
    emaila = models.EmailField(unique=True)
    rola = models.CharField(max_length=20, choices=[('admin', 'Admin'), ('langilea', 'Langilea')])
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    password = models.CharField(max_length=128, default='changeme123')

    objects = ErabiltzaileaManager()

    USERNAME_FIELD = 'emaila'
    REQUIRED_FIELDS = ['izena', 'abizena']

    def __str__(self):
        return f"{self.izena} {self.abizena}"

class Fitxaketa(models.Model):
    class Mota(models.TextChoices):
        SARRERA = 'sarrera', _('Sarrera')
        IRTEERA = 'irteera', _('Irteera')

    erabiltzailea = models.ForeignKey(Erabiltzailea, on_delete=models.CASCADE)
    noiz = models.DateTimeField(auto_now_add=True)
    mota = models.CharField(
        max_length=10,
        choices=Mota.choices
    )
    kokapena_lat = models.FloatField()
    kokapena_lon = models.FloatField()

    def __str__(self):
        return f"{self.erabiltzailea} - {self.get_mota_display()} - {self.noiz}"


class Txostena(models.Model):
    erabiltzailea = models.ForeignKey(Erabiltzailea, on_delete=models.CASCADE)
    hasiera_data = models.DateField()
    amaiera_data = models.DateField()
    sortu_data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Txostena: {self.erabiltzailea} ({self.hasiera_data} - {self.amaiera_data})"