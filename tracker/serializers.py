from rest_framework import serializers
from .models import TrackPoint, PlannedStop, StopEvent, Alert, Configuracion

class TrackPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrackPoint
        fields = '__all__'

class PlannedStopSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlannedStop
        fields = '__all__'

class StopEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = StopEvent
        fields = '__all__'

class AlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alert
        fields = '__all__'

class ConfiguracionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Configuracion
        fields = '__all__'