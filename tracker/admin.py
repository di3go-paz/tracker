from django.contrib import admin
from .models import PlannedStop, TrackPoint, StopEvent, Alert, Configuracion

admin.site.register(PlannedStop)
admin.site.register(TrackPoint)
admin.site.register(StopEvent)
admin.site.register(Alert)
admin.site.register(Configuracion)