from rest_framework import serializers
from .models import Equipment, EquipmentUpload

class EquipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipment
        fields = '__all__'

class EquipmentUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = EquipmentUpload
        fields = '__all__'

class SummarySerializer(serializers.Serializer):
    total_count = serializers.IntegerField()
    average_flowrate = serializers.FloatField()
    average_pressure = serializers.FloatField()
    average_temperature = serializers.FloatField()
    equipment_types = serializers.DictField()
