from django.db import models

class PlannedStop(models.Model):
    nombre = models.CharField(max_length=255)
    tipo = models.CharField(max_length=20, choices=[('cliente', "Cliente"), ('proveedor', 'Proveedor'), ('bencinera', 'Bencinera'), ('bodega', 'Bodega')])
    direccion = models.CharField(max_length=255)
    lat = models.DecimalField(max_digits=9, decimal_places=6)
    lng = models.DecimalField(max_digits=9, decimal_places=6)
    radio_metros = models.IntegerField()

    def __str__(self):
        return self.nombre
    
class TrackPoint(models.Model):
    lat = models.DecimalField(max_digits=9, decimal_places=6)
    lng = models.DecimalField(max_digits=9, decimal_places=6)
    velocidad = models.DecimalField(max_digits=5, decimal_places=2)
    timestamp = models.DateTimeField()
    received_at = models.DateTimeField(auto_now_add=True)
    was_offline = models.BooleanField(default=False)

    def __str__(self):
        return str(self.timestamp)
    
class StopEvent(models.Model):
    lat = models.DecimalField(max_digits=9, decimal_places=6)
    lng = models.DecimalField(max_digits=9, decimal_places=6)
    hora_inicio = models.DateTimeField()
    hora_fin = models.DateTimeField()
    duracion_minutos = models.IntegerField()
    planned_stop = models.ForeignKey(
        PlannedStop,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    def __str__(self):
        return str(self.hora_inicio)
    
class Alert(models.Model):
    lat = models.DecimalField(max_digits=9, decimal_places=6)
    lng = models.DecimalField(max_digits=9, decimal_places=6)
    duracion_minutos = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    resuelta = models.BooleanField(default=False)

    def __str__(self):
        return f"Alerta - {self.timestamp}"
    
class Configuracion(models.Model):
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()

    def __str__(self):
        return f"Configuración - {self.hora_inicio} a {self.hora_fin}"