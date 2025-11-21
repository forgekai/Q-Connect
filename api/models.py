from django.db import models

class Pregunta(models.Model):
    pregunta1 = models.CharField(max_length=255)
    pregunta2 = models.CharField(max_length=255)
    pregunta3 = models.CharField(max_length=255)
    pregunta4 = models.CharField(max_length=255)
    respuesta = models.CharField(max_length=255)

    def __str__(self):
        return self.pregunta1
