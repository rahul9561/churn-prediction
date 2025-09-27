from rest_framework import serializers
from .models import CustomerPrediction

class PredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerPrediction
        fields = "__all__"
