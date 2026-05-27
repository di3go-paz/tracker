from django.shortcuts import render
from rest_framework import viewsets
from .models import TrackPoint, PlannedStop, StopEvent, Alert, Configuracion
from .serializers import TrackPointSerializer, PlannedStopSerializer, StopEventSerializer, AlertSerializer, ConfiguracionSerializer
from django.utils import timezone
from datetime import timedelta
from math import radians, sin, cos, sqrt, atan2

class TrackPointViewSet(viewsets.ModelViewSet):
    queryset = TrackPoint.objects.all()
    serializer_class = TrackPointSerializer

    def perform_create(self, serializer):
        trackpoint = serializer.save()
        verificar_parada_no_autorizada(trackpoint)

class PlannedStopViewSet(viewsets.ModelViewSet):
    queryset = PlannedStop.objects.all()
    serializer_class = PlannedStopSerializer

class StopEventViewSet(viewsets.ModelViewSet):
    queryset = StopEvent.objects.all()
    serializer_class = StopEventSerializer

class AlertViewSet(viewsets.ModelViewSet):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer

class ConfiguracionViewSet(viewsets.ModelViewSet):
    queryset = Configuracion.objects.all()
    serializer_class = ConfiguracionSerializer


def esta_en_parada_planificada(lat, lng):
    for parada in PlannedStop.objects.all():
        R = 6371000
        lat1, lon1 = radians(float(lat)), radians(float(lng))
        lat2, lon2 = radians(float(parada.lat)), radians(float(parada.lng))
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        a = sin(dlat/2)**2 + cos(lat1)*cos(lat2)*sin(dlon/2)**2
        distancia = R * 2 * atan2(sqrt(a), sqrt(1-a))
        if distancia <= parada.radio_metros:
            return True
    return False

def verificar_parada_no_autorizada(trackpoint):
    hace_30_minutos = timezone.now() - timedelta(minutes=30)
    rachas = TrackPoint.objects.filter(
        timestamp__gte=hace_30_minutos
    ).order_by('-timestamp')
    if trackpoint.velocidad!=0:
        return
    for punto in rachas:
        if punto.velocidad != 0:
            break
    else:
     return
    inicio_racha = punto.timestamp
    minutos_parado = (timezone.now() - inicio_racha).total_seconds() / 60
    if esta_en_parada_planificada(trackpoint.lat, trackpoint.lng):
        return
    if minutos_parado >= 5:
        Alert.objects.create(
            lat=trackpoint.lat,
            lng=trackpoint.lng,
            duracion_minutos=minutos_parado
        )